# Changelog

All notable changes to `my-arch-install` will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.5.1] - 2026-11-29

### Fixed
- Pass explicit `-t ext4` and `-t vfat` filesystem flags when mounting target root and EFI partitions to avoid `ext3`/`ext2` kernel feature-incompatibility probe warnings.
- Temporarily raise kernel console log suppression (`console_loglevel = 3` in `/proc/sys/kernel/printk`) while the live TUI runs and restore the original setting on exit so kernel `dmesg` warnings do not overwrite TTY borders.

## [0.5.0] - 2026-11-29

### Added
- Add `DESKTOP PROFILE` selector in Step 5 (`kde` minimal Plasma Wayland or `minimal` TTY-only without DE).
- Keep hardware drivers (`intel-ucode`, `mesa`, `libva-intel-driver`), PipeWire audio stack (`pipewire`, `pipewire-alsa`, `pipewire-pulse`, `wireplumber`), `networkmanager`, and `zram-generator` in the `minimal` profile so future DE/WM installs need no base driver/audio setup.
- Split `config/packages.toml` audio/font packages from KDE-only apps (`desktop_only = true`) and add `minimal_default` flags so optional packages and official repo search remain selectable in Step 6.
- Show selected desktop profile in Step 7 review summary.

### Fixed
- Only enable `plasmalogin.service` when `desktop_profile == "kde"` so `minimal` installs boot cleanly to Arch TTY login.

## [0.4.0] - 2026-11-26

### Added
- Add interactive `SHELL` selector in Step 5 (`bash` default or `zsh` modern stack).
- Add `zsh_setup.py` containing the 13 curated Arch packages (`zsh`, `git`, `starship`, `zoxide`, `fzf`, `atuin`, `eza`, `bat`, `fd`, `ripgrep`, `git-delta`, `pkgfile`, `ttf-jetbrains-mono-nerd`) and templates for `~/.zshrc`, `~/.config/starship.toml`, and `~/.config/atuin/config.toml`.
- Automatically configure user shell (`/usr/bin/zsh`), `pkgfile --update`, Zinit clone, global `git-delta` settings, `atuin import auto`, and Konsole `JetBrainsMono Nerd Font` profile when `zsh` is selected.
- Show selected login shell in Step 7 review summary.

## [0.3.5] - 2026-11-24

### Added
- Add `Silent boot` toggle in Step 5 (`Options & Mirrors`) to append `quiet loglevel=3 systemd.show_status=auto rd.udev.log_level=3 vt.global_cursor_default=0` to the kernel command line.
- Add `Boot menu timeout` option (`0s / 1s / 3s / 5s / 10s`) in Step 5 for `systemd-boot`'s `loader.conf` (`0s` boots directly while holding `Space` opens the menu).
- Display `systemd-boot` timeout and silent boot settings in Step 7 review summary.

### Fixed
- Match both `Package (N)` (`VerbosePkgLists` on) and `Packages (N)` headers, non-TTY verification lines (`checking keyring...`), and `installing <pkg>...` / `upgrading <pkg>...` lines in `PacmanProgressTracker` so Step 3 updates smoothly across downloading, verifying, installing, and hook phases.

## [0.3.4] - 2026-11-24

### Added
- Collapse locked core dependencies in Step 6 under an expandable `[ + ] Required Core Packages` row by default so toggleable packages stay front and center.
- Tag remaining non-boot removable USB drives with `[USB]` in Step 4 disk labels.

### Fixed
- Exclude Live ISO boot media reliably in Step 4 by walking full `lsblk` hierarchies (`lsblk -s`), `/proc/cmdline` boot labels/devices, `iso9660`/`ARCH_`/`Ventoy` markers, and `/run/archiso/*` mountpoints.
- Keep disabled group headers visible above the highlighted item when scrolling back up in Step 5 and Step 6.
- Focus `#log-drawer` when Details (`L`) is opened so `Left`/`Right` scroll horizontally and `Up`/`Down` scroll vertically.
- Parse `Packages (N)` and `<pkg> downloading...` lines in `PacmanProgressTracker` so Step 3 shows active package download counts and progress instead of staying static at `Retrieving packages...`.

## [0.3.3] - 2026-11-21

### Changed
- Balance left and right grid panes evenly (`grid-columns: 1fr 1fr`).
- Remove redundant `Search` and `Sync Repo DB` buttons from Step 6's official repository search tab (`Enter` triggers search and auto-syncs the temporary DB).
- Reorder Step 5 mirror options so `Install reflector on target` sits above contextual mirror actions, showing `Countries` and `Optimize mirrors now` only for relevant mirror modes.

### Fixed
- Poll elapsed installation time every `0.2s` and update only on whole-second changes so the header clock never skips seconds.
- Track manual vs automatic log scrolling explicitly with post-refresh `scroll_end` and `max_lines=5000` so Step 8's live log drawer stays synced across all installation steps without toggling Details off/on.
- Add `Down`/`Up` arrow navigation between modal inputs and `Cancel`/`Install` buttons in `ConfirmInstallModal` and `CountriesModal`.

## [0.3.2] - 2026-11-20

### Fixed
- Pass Rich `Text` renderables to `OptionList` items so `[ ON ]`, `[ OFF]`, `[LOCK]`, `[ * ]`, and `[    ]` indicators are never stripped as Rich markup and display high-contrast status colors.
- Switch `#grid-body` column sizing from `56% 44%` to `56fr 44fr` so the 2-column gutter no longer clips the right border of `#right-pane`.
- Keep unfocused action buttons (`Next ->`, `Start Install`, etc.) in a neutral uniform style so only the actually focused button appears highlighted.
- Update localization, disk, and option rows in place with `replace_option_prompt` instead of rebuilding lists so scroll position and cursor remain steady on selection.
- Show and hide the Step 3 root password section contextually based on the `Use same password for root` toggle.
- Sync the Step 8 log drawer directly from `/tmp/my-arch-install.log` with `read_appended_log_lines`, support keyboard/mouse scrolling, and auto-scroll only when the user is at the bottom of the log.

## [0.3.1] - 2026-11-20

### Fixed
- Expose the `control` property on `CleanToggle.Changed` so Textual `@on(..., "#selector")` handlers match without raising `OnDecoratorError`.
- Increase CSS selector specificity on `#window-frame` and `#modal-box` buttons and inputs so Textual's default `tall` borders do not reappear on primary, hovered, or active states.

## [0.3.0] - 2026-11-20

### Changed
- Rewrite the TUI layout and styling for larger screen utilization (`96%` width up to `152` cols, `94%` height up to `46` rows) and cleaner typography.
- Replace built-in `Switch`, `RadioSet`, `TabbedContent`, `ProgressBar`, and `tall` borders with console-safe custom widgets (`CleanToggle`, `CleanProgressBar`, `CleanScrollBarRender`, flat tab switchers, and solid borders) to eliminate `#` rendering artifacts on Linux TTY.
- Register custom `tty-clean` and `modern-dark` themes calibrated for solid-black TTY contrast and 16-color ANSI mapping.
- Consolidate Step 5 options into a single arrow-navigable list and enable arrow-key (`Up`/`Down`/`Left`/`Right`) navigation across all screens without requiring `Tab`.
- Trim verbose, promotional, and redundant text across screens and `config/packages.toml`.

## [0.2.1] - 2026-11-20

### Fixed
- Move temporary AUR helper builds from RAM-capped `/tmp` `tmpfs` to disk-backed `/var/tmp/my-arch-install-aur` (still wiped cleanly via `trap EXIT` and `finally` cleanup) to prevent `No space left on device` during `paru` compilation.
- Pass a temporary `makepkg.conf` with `OPTIONS+=(!debug)` and `CARGO_INCREMENTAL=0` when building the AUR helper to avoid `debuginfo=2` disk bloat and unwanted `-debug` package installation.
- Extract diagnostic error lines (`error:`, `==> ERROR:`, `No space left`) in `CommandError` so cleanup logs do not hide the actual failure reason.

## [0.2.0] - 2026-11-20

### Added
- Display the application version in the TUI window header across all screens and in the session log header.
- Configure `pyproject.toml` to read the package version dynamically from `my_arch_install.__version__`.
- Stream AUR helper build output lines to the collapsible log drawer (`L`) during installation.

### Fixed
- Run AUR temporary build directory creation and `makepkg -sirc` inside a single `arch-chroot -S` invocation so both share the same ephemeral `/tmp` `tmpfs` mount.
- Mount the EFI System Partition (`/mnt/boot`) with `-o uid=0,gid=0,fmask=0077,dmask=0077` to resolve `bootctl` world-accessible `/boot` warnings.
- Automatically sync `multilib.db` when running official package searches (`pacman -Ss`) if `[multilib]` was enabled after an earlier database sync.

## [0.1.0] - 2026-11-20

### Added
- Initial core installation engine (`ext4`, GPT UEFI, `zram-generator`, `linux-zen`, `systemd-boot`, minimal KDE Plasma).
- Curated package catalog (`config/packages.toml`) with built-in descriptions and rationale.
- Isolated `/tmp` official package search (`pacman -Ss` / `pacman -Si`) and Reflector mirror ranking.
