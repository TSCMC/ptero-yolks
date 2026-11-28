# Eggs

Pterodactyl eggs for Minecraft that use this repo's images by default. They are generated, so don't edit `out/` by hand.

- `sources.json`: the upstream egg for each output, as `name: raw URL`. Upstream must be a Pterodactyl (`PTDL_v2`) egg.
- `sync.py`: downloads each source and rewrites `docker_images` so every Java version built here (`java/<N>/Dockerfile`) uses `ghcr.io/tscmc/ptero-yolks:java_<N>`, newest first. The panel picks the first image as the default. Java versions upstream lists but we don't build stay on the upstream image, after ours.
- `out/`: the generated eggs. Import these into the panel.

The `sync eggs` workflow runs weekly, when a Java image directory changes, and on demand, and commits any changes to `out/`.

## Installing on the panel

1. **Download the eggs.** Save each egg you want from [`out/`](out/) (open the file, then use "Download raw file"). You can also use its raw URL, which looks like `https://raw.githubusercontent.com/TSCMC/ptero-yolks/main/eggs/out/paper.json`.
2. **Create a nest.** In the panel, go to Admin → Nests → Create New. Give it a name such as "Minecraft (tscmc)" and save. Doing this once keeps these eggs separate from the built-in Minecraft nest.
3. **Import the eggs.** On Admin → Nests, click "Import Egg", choose the egg file, pick the nest from step 2 and click Import. Repeat for each egg.
4. **Create servers** with these eggs. The newest Java image is selected by default. Pick a lower Java version if the Minecraft version needs it (older Minecraft versions, especially modded ones, often need Java 8, 11 or 17). Users can also change the image later on the server's Startup page.

To move an existing server onto one of these eggs, go to Admin → Servers → the server → Startup. Change Nest and Egg there, then pick a Docker image from the list. Reinstall the server only if you need the new egg's install script to run. Reinstalling can overwrite server files.

## Updating

The panel doesn't fetch updates by itself. When a `Sync eggs from upstream` commit changes an egg, open that egg under Admin → Nests → your nest. Click "Update Egg" and upload the new file from `out/`. Existing servers keep their variables.

## Maintaining

**To add an egg:** add a line to `sources.json` and push.

