# Maintaining the PreForm Flatpak

## Build and run

Install `flatpak` and `flatpak-builder` with your distribution's package manager, then run the following commands.

```sh
flatpak remote-add --user --if-not-exists flathub https://flathub.org/repo/flathub.flatpakrepo
flatpak install --user flathub org.winehq.Wine/x86_64/stable-25.08
flatpak-builder --user --install-deps-from=flathub --force-clean --install build-dir com.formlabs.PreForm.yml
flatpak run com.formlabs.PreForm
```

On immutable distributions, you may need to use `flatpak run org.flatpak.Builder` instead
of `flatpak-builder` after installing the Flatpak Builder runtime.

## Publishing the repository

In **Settings → Pages**, select **GitHub Actions** as the source.

If the Actions repository secret `FLATPAK_GPG_PRIVATE_KEY` is already set
to the dedicated signing key, skip key creation. Otherwise, run these
commands once in a private terminal on a trusted machine with GnuPG.

```sh
gpg --batch --pinentry-mode loopback --passphrase '' --quick-generate-key 'PreForm Flatpak repository' rsa3072 sign 0
gpg --armor --export-secret-keys 'PreForm Flatpak repository'
```

Under **Settings → Secrets and variables → Actions → New repository secret**,
name the secret `FLATPAK_GPG_PRIVATE_KEY` and paste the complete private key
block, including the BEGIN and END lines. The workflow expects a key without
a passphrase. Keep a secure backup because existing installations trust this
key for future updates.

With the workflow on the default branch, run **Actions → Publish Flatpak
repository → Run workflow** to publish the latest stable release. Successful
release builds trigger the same workflow automatically. Each deployment
replaces the Pages site with a signed repository containing only GitHub's
latest stable release. The workflow skips static deltas and checks the site
size before deploying.
