# PreForm Flatpak (unofficial)

Run Formlabs PreForm on x86_64 Linux using Wine bundled in a Flatpak.
Host Wine is not required.

## Disclaimer

**!!! This flatpak is not verified by, affiliated with, sponsored or supported by Formlabs in any way. !!!**

I work for Formlabs, but this is an independent personal project, not an official Formlabs project.
It was created using only publicly available tools; no internal Formlabs tools or source code were used.

## Install from the Flatpak repository

Once the first GitHub Pages deployment is live, use these commands for a fresh
installation with updates through Flatpak. Flathub supplies the runtime.

```sh
flatpak remote-add --user --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo
flatpak remote-add --user --if-not-exists preform https://ijanos.github.io/preform-wine-flatpak/preform.flatpakrepo
flatpak install --user preform com.formlabs.PreForm
```

Run `flatpak update --user com.formlabs.PreForm` for subsequent releases.
Adding the remote alone won't switch an existing bundle installation to it.

## Install from a release

Download `PreForm-<version>-x86_64-wine.flatpak` from a [GitHub release](https://github.com/ijanos/preform-wine-flatpak/releases).

Double-click the file to install it. If that doesn’t work, use the terminal.
First, enable Flathub if you haven’t already.

```sh
flatpak remote-add --user --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo
```

Then install the bundle, replacing the example filename with the one you downloaded.

```sh
flatpak install --user ./PreForm-3.66.1.681-x86_64-wine.flatpak
```

## Run PreForm

After either installation method, launch PreForm from your applications menu or run

```sh
flatpak run com.formlabs.PreForm
```

## Limitations

- Automatic printer discovery is disabled by a Wine compatibility workaround.
- PreForm’s built-in updater is disabled. Use Flatpak to update a repository
  installation, or install the latest release bundle manually.

## Files and troubleshooting

The app can access Documents and Downloads. To allow another directory use
Flatseal or this commandline:

```sh
flatpak override --user --filesystem=/absolute/path/to/models com.formlabs.PreForm
```

Wine's private prefix is `~/.var/app/com.formlabs.PreForm/data/wine`.
For diagnostic logging or software OpenGL:

```sh
flatpak run --env=WINEDEBUG=+seh,+loaddll com.formlabs.PreForm
flatpak run com.formlabs.PreForm --openglBackend software
```

## For maintainers

For local builds and repository publishing, see the [maintainer guide](MAINTAINING.md).

## License

The Flatpak generation code is licensed under CC0.
PreForm itself remains subject to Formlabs' license.
