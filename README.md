<p align="center">
  <img src="packaging/icons/zapfast.svg" alt="Sottovoce logo" width="72" height="72">
</p>

<h1 align="center">Sottovoce</h1>

<p align="center"><strong>WhatsApp on the desktop, with everything unnecessary removed.</strong><br>
<em>Sottovoce</em> is Italian for "in a low voice". A dark, flat restyle of <a href="https://github.com/crmne/zapfast">ZapFast</a>, the native WhatsApp client written in Rust.</p>

<p align="center">
  <img src="https://img.shields.io/badge/Built_with-Rust-4cb386" alt="Built with Rust">
  <img src="https://img.shields.io/badge/Based_on-ZapFast_0.22.2-24292f" alt="Based on ZapFast 0.22.2">
  <a href="LICENSE"><img src="https://img.shields.io/badge/License-MIT-4cb386" alt="MIT license"></a>
</p>

![A conversation without message bubbles or profile pictures](docs/screenshots/bubbles.png)

No browser engine and no web view: the interface is drawn natively with
[egui](https://www.egui.rs), and it links to your phone as a companion device
through [whatsapp-rust](https://github.com/oxidezap/whatsapp-rust).

## What is different from ZapFast

The look, and one fix. Features, layout, encryption and protocol are ZapFast's own.

| | ZapFast | Sottovoce |
|---|---|---|
| **Messages** | Bubbles with tails and shadows | Plain text: yours on the right, theirs on the left |
| **People** | Profile pictures everywhere | Names only; pictures stay in contact info and your own profile |
| **Colour** | WhatsApp's dark blue-green | One near-black plane, neutral greys, a single quiet green |
| **Depth** | Shadows, raised edges, doodle wallpaper | Flat; only menus and dialogs float |
| **Icons** | Lucide | iOS style, from [Framework7 Icons](https://framework7.io/icons/) |
| **Font** | The system's | Inter (the system's is one setting away) |

The light theme is flat as well, but keeps its bubbles and colours.

The fix: a channel you muted on your phone no longer sends a notification for
the first post ZapFast receives from it.

## Screenshots

All of them show ZapFast's built-in demo chats, not real ones.

| Group, quotes and a poll | Files, voice messages and links |
|---|---|
| ![A group chat with sender names, quotes and a poll](docs/screenshots/quotes.png) | ![A chat with a file, voice messages and a link](docs/screenshots/chat.png) |

| Contact info | Calls |
|---|---|
| ![The contact info panel](docs/screenshots/info.png) | ![The call history](docs/screenshots/calls.png) |

| Chat menu | Light theme |
|---|---|
| ![The context menu of a chat](docs/screenshots/chat-menu.png) | ![The light theme](docs/screenshots/light.png) |

## Build and install

There are no ready-made downloads. This version has been built and used on
Linux only (CachyOS, KDE Plasma on Wayland); ZapFast itself also supports
macOS and Windows.

You need [Rust](https://rustup.rs), a C++ compiler, CMake, clang, and the ALSA
and PipeWire headers:

```sh
# Arch, CachyOS
sudo pacman -S --needed base-devel cmake clang alsa-lib pipewire
# Debian, Ubuntu
sudo apt install build-essential cmake clang libclang-dev pkg-config libasound2-dev libpipewire-0.3-dev
```

Then:

```sh
cargo build --release --locked
./install.sh
```

The script installs `~/.local/bin/sottovoce` and adds it to your menu, taking
over the ZapFast entry if there is one. A packaged ZapFast stays installed, and your settings and menu
entry are backed up first. Both versions share the same linked account and
chats, so there is no need to link again. That is also why its folders and the
built program are still called `zapfast`.

To look around without a WhatsApp account:

```sh
cargo run --features demo -- --demo
```

## Updates

Automatic updates are off: they would install the original ZapFast over this
version. To update, pull this repository, build and run the installer again.

## Is it safe to use?

This is an unofficial client, not affiliated with WhatsApp or Meta. Using one
may be against WhatsApp's terms of service and could get an account suspended.
Use it at your own risk. WhatsApp is a trademark of WhatsApp LLC.

## Credits

Sottovoce is an independent project, not made or endorsed by ZapFast's author.

ZapFast is made by [Carmine Paolino](https://github.com/crmne) and its
contributors, whose full history is kept here. If you like how it works, star
or support [the original](https://github.com/crmne/zapfast). Please report
Sottovoce's problems here, not there.

Icons by [Framework7](https://framework7.io/icons/) (MIT), typeface
[Inter](https://rsms.me/inter/) (OFL). See
[THIRD-PARTY-NOTICES.md](THIRD-PARTY-NOTICES.md) for the rest.

Licensed under the [MIT License](LICENSE).
