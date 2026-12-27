# PreForm Flatpak (unofficial)

Run Formlabs PreForm on x86_64 Linux. The Flatpak includes Wine.

**Formlabs does not verify, sponsor, or support this unofficial Flatpak.**

I work for Formlabs. This independent personal project has no affiliation with
Formlabs. I used only public tools and no internal Formlabs source code.

## Install

Both installation methods use Flathub for the runtime. Enable it once.

```sh
flatpak remote-add --user --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo
```

### Install from the repository (recommended)

Use this method to get updates through Flatpak.

```sh
flatpak remote-add --user --if-not-exists preform https://ijanos.github.io/preform-wine-flatpak/preform.flatpakrepo
flatpak install --user preform com.formlabs.PreForm
```

If you installed a bundle with `--user`, add `--reinstall` to the install
command above to switch to the repository. This uninstalls the app first.

To update, run `flatpak update --user com.formlabs.PreForm`.

### Install a release manually

Download the `.flatpak` file from the [latest GitHub release](https://github.com/ijanos/preform-wine-flatpak/releases/latest)
and double-click it. For terminal installation, replace the filename below
with the downloaded file’s path.

```sh
flatpak install --user ./filename.flatpak
```

Repeat for each update.

## Run PreForm

Launch PreForm from your applications menu or run

```sh
flatpak run com.formlabs.PreForm
```

## Limitations

- Automatic printer discovery is disabled by a Wine compatibility workaround.
- PreForm’s built-in updater is disabled.

## Files and troubleshooting

The app can access Documents and Downloads. Use Flatseal to allow other
directories, or run this command to share `~/Models`.

```sh
flatpak override --user --filesystem="$HOME/Models" com.formlabs.PreForm
```

Wine's private prefix is `~/.var/app/com.formlabs.PreForm/data/wine`.
The first command enables Wine logging. The second uses software OpenGL.

```sh
flatpak run --env=WINEDEBUG=+seh,+loaddll com.formlabs.PreForm
flatpak run com.formlabs.PreForm --openglBackend software
```

## For maintainers

For local builds and repository publishing, see the [maintainer guide](MAINTAINING.md).

## License

The Flatpak generation code is licensed under CC0.
PreForm itself remains subject to Formlabs' license.
