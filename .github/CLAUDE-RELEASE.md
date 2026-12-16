# Claude Directory releases

Edit the plugin on main. GitHub Actions checks pull requests and updates the moving claude-release tag on pushes to main. Each package commit points to the previous package and records the source commit in its message. The tag includes the Claude manifest, .mcp.json, README, LICENSE, and skills/<name>/SKILL.md and Markdown files directly under each skill’s references directory. The packaged README.md comes from [.github/claude/README.md](claude/README.md). The repository README, artwork, Registry records and workflow files stay out of the tag. Unexpected files under skills stop the build. The Agent Plugins files plugin.json and mcp.json stay on main.

The version in the main Claude manifest is a minimum. Set it to a higher version to request that release. Otherwise a package change automatically increments the patch in the generated manifest only. Unrelated commits do not move the tag. Read the actual release version from the tag.

Run the Claude release workflow on main to retry a failed build. The workflow only updates the Git tag. Claude Directory tracks that tag and handles scanning and publication. Check the commit in Versions before publishing a pending update.
