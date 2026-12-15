# Claude Directory releases

Edit the plugin on main. GitHub Actions checks pull requests and updates the moving claude-release tag on pushes to main. Each package commit points to the previous package and records the source commit in its message. The tag includes the Claude manifest, .mcp.json, README, LICENSE, and Markdown skills and references. The Agent Plugins files plugin.json and mcp.json stay on main.

The version in the main Claude manifest is a minimum. Set it to a higher version to request that release. Otherwise a package change automatically increments the patch in the generated manifest only. Unrelated commits do not move the tag. Read the actual release version from the tag.

Run the Claude release workflow on main to retry a failed build. The workflow only updates the Git tag. Claude Directory tracks that tag and handles scanning and publication. Check the commit in Versions before publishing a pending update.
