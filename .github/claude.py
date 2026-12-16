"""Build the Claude-only package from the checked-out commit."""
import json
import os
import re
import subprocess
import sys
import tempfile

TAG = "refs/tags/claude-release"
MANIFEST = ".claude-plugin/plugin.json"
CLAUDE_README = ".github/claude/README.md"
REQUIRED = {MANIFEST, ".mcp.json", "LICENSE", CLAUDE_README}
SKILL = re.compile(r"skills/[a-z0-9-]+/(SKILL[.]md|references/[a-zA-Z0-9_.-]+[.]md)")


def git(*args, data=None):
    return subprocess.check_output(["git", *args], input=data)


def oid(ref):
    return git("rev-parse", "--verify", ref).decode().strip()


def version(manifest):
    value = manifest["version"]
    if not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", value):
        raise ValueError("Expected a numeric major.minor.patch version")
    return tuple(map(int, value.split(".")))


def package(previous):
    entries = git("ls-tree", "-rz", "HEAD", "--", *sorted(REQUIRED), "skills")
    files = set()
    selected = []
    for entry in entries.split(b"\0"):
        if not entry:
            continue
        meta, path = entry.decode().split("\t", 1)
        if not meta.startswith("100644 blob ") or (path not in REQUIRED and not SKILL.fullmatch(path)):
            raise ValueError(f"Unexpected package file or mode: {path}")
        if "\0" in git("show", "HEAD:" + path).decode():
            raise ValueError(f"Binary file: {path}")
        files.add(path)
        target = "README.md" if path == CLAUDE_README else path
        selected.append(f"{meta}\t{target}\0".encode())
    if REQUIRED - files or not any(p.endswith("/SKILL.md") for p in files):
        raise ValueError("Missing required files or skills")
    config = json.loads(git("show", "HEAD:.mcp.json"))
    server = config["mcpServers"]["atomic-agi"]
    if server["type"] != "http" or server["url"] != "https://app.atomicagi.com/api/mcp":
        raise ValueError("Check the Atomic MCP endpoint")

    git("update-index", "-z", "--index-info", data=b"".join(selected))
    old = json.loads(git("show", previous + ":" + MANIFEST))
    manifest = json.loads(git("show", "HEAD:" + MANIFEST))
    if manifest["name"] != old["name"]:
        raise ValueError("Plugin name changed")
    # Ignore version drift when a previous package auto-incremented the patch.
    if version(manifest) <= version(old):
        manifest["version"] = old["version"]
        changes = git("diff", "--cached", "--name-only", previous, "--", ".", ":!" + MANIFEST)
        if not changes and manifest == old:
            return None
        major, minor, patch = version(old)
        manifest["version"] = f"{major}.{minor}.{patch + 1}"
        data = (json.dumps(manifest, indent=2, ensure_ascii=False) + "\n").encode()
        blob = git("hash-object", "-w", "--stdin", data=data).decode().strip()
        git("update-index", "--add", "--cacheinfo", "100644", blob, MANIFEST)
    tree = git("write-tree").decode().strip()
    verify_tree(tree)
    return tree, manifest["version"]


def verify_tree(tree):
    paths = git("ls-tree", "-rz", "--name-only", tree).decode().split("\0")
    for path in filter(None, paths):
        if path not in {MANIFEST, ".mcp.json", "LICENSE", "README.md"} and not SKILL.fullmatch(path):
            raise ValueError(f"Unexpected Claude release path: {path}")
    if oid(tree + ":README.md") != oid("HEAD:" + CLAUDE_README):
        raise ValueError("Claude release must use the dedicated README")


def main():
    previous = oid(TAG)
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["GIT_INDEX_FILE"] = tmp + "/index"
        result = package(previous)
    if not result:
        print("Claude package unchanged")
        return
    tree, label = result
    source = oid("HEAD")
    message = f"Claude plugin v{label} from {source}"
    print(message, tree, flush=True)
    if sys.argv[1:] != ["--publish"]:
        return
    if git("ls-remote", "origin", "refs/heads/main").split()[0].decode() != source:
        sys.exit("Only the latest main commit can publish")
    commit = git("commit-tree", tree, "-p", previous, "-m", message).decode().strip()
    git("push", "--force-with-lease=" + TAG + ":" + previous, "origin", commit + ":" + TAG)


if __name__ == "__main__":
    main()
