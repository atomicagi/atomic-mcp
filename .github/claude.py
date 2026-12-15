"""Build the Claude Directory tree from committed files without switching branches."""
import json
import os
import re
import subprocess
import sys
import tempfile

BRANCH = "release/claude"
PREVIOUS = "refs/remotes/origin/" + BRANCH
MANIFEST = ".claude-plugin/plugin.json"


def git(*args, data=None):
    return subprocess.check_output(["git", *args], input=data)


def version(ref):
    value = json.loads(git("show", f"{ref}:{MANIFEST}"))["version"]
    if not re.fullmatch(r"(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)\.(0|[1-9][0-9]*)", value):
        raise ValueError("Expected a numeric major.minor.patch version")
    return tuple(map(int, value.split(".")))


def build():
    required = {MANIFEST, ".mcp.json", "LICENSE", "README.md"}
    entries = git("ls-tree", "-rz", "HEAD", "--", *sorted(required), "skills")
    files = set()
    for entry in entries.rstrip(b"\0").split(b"\0"):
        meta, path = entry.decode().split("\t", 1)
        if not meta.startswith("100644 blob ") or (path not in required and not path.endswith(".md")):
            raise ValueError(f"Unexpected package file or mode: {path}")
        text = git("show", "HEAD:" + path).decode()
        if "\0" in text:
            raise ValueError(f"Binary file: {path}")
        if path == "README.md":
            body, marker, _ = text.partition("\n## MCP setup and development\n")
            if not marker:
                raise ValueError("Missing README package boundary")
            text = body.rstrip() + "\n"
        if path == ".mcp.json":
            server = json.loads(text)["mcpServers"]["atomic-agi"]
            if server["type"] != "http" or server["url"] != "https://app.atomicagi.com/api/mcp":
                raise ValueError("Check the Atomic MCP endpoint")
        blob = git("hash-object", "-w", "--stdin", data=text.encode()).strip().decode()
        git("update-index", "--add", "--cacheinfo", "100644", blob, path)
        files.add(path)
    if required - files or not any(p.endswith("/SKILL.md") for p in files):
        raise ValueError("Missing required files or skills")
    return git("write-tree").strip().decode()


def main():
    with tempfile.TemporaryDirectory() as tmp:
        os.environ["GIT_INDEX_FILE"] = tmp + "/index"
        tree = build()
    print("Claude tree", tree, flush=True)
    previous = git("rev-parse", PREVIOUS).strip().decode()
    if tree == git("rev-parse", previous + "^{tree}").strip().decode():
        print("Package unchanged")
        return
    current = version(tree)
    if current <= version(previous):
        sys.exit("Increase the Claude plugin version before merging")
    if sys.argv[1:] != ["--publish"]:
        return
    source = git("rev-parse", "HEAD").strip().decode()
    if git("ls-remote", "origin", "refs/heads/main").split()[0].decode() != source:
        sys.exit("Only the latest main commit can publish")
    label = ".".join(map(str, current))
    message = f"Claude plugin v{label} from {source}"
    commit = git("commit-tree", tree, "-p", previous, "-m", message).strip().decode()
    git("push", "origin", f"{commit}:refs/heads/{BRANCH}")


if __name__ == "__main__":
    main()
