# EdgeWeave for Metalio E-Ink 4 (unofficial)

The latest version of this preview has not been verified on a real device yet; it has only passed automated tests and simulation.

[繁體中文](README.zh-TW.md)

Firmware images for the Metalio E-Ink 4 (ESP32-S3, 3.97-inch e-paper) that replace the system of the manufacturer with [EdgeWeave](https://github.com/edgeweave-labs/edgeweave).
A device that already runs EdgeWeave finds its updates here, checks their signature and installs them by itself.

GitHub updates require a release signature. An owner's paired Hub can also send firmware they built themselves; the device checks the pairing for that path. The same pairing check applies in rescue mode.

**This is a preview.** It runs on one real device of ours. Expect rough edges, and read [what it is for](#what-it-is-for-and-what-it-is-not) before you install anything.

**This is not official firmware.** It is not made, checked or supported by the manufacturer of the Metalio E-Ink 4. The name of the device is used only to say which hardware the images are for.

This repository holds finished images and their documents. The source code of the system for this device has not been published yet;
the libraries it is built on have: the [EdgeWeave SDK](https://github.com/edgeweave-labs/edgeweave-sdk), [BorrowLink](https://github.com/edgeweave-labs/borrowlink) and [Molt](https://github.com/edgeweave-labs/molt).

## What it is for, and what it is not

| | |
|---|---|
| Device | Metalio E-Ink 4 only. An image for this board does not run on another one |
| Installed from | **Only a device that already runs EdgeWeave.** There is no way yet to install it over the system of the manufacturer, and no tool here that saves that system first |
| Tested on | One real device, and a simulator |
| Language | The screen is in Traditional Chinese only |
| Time zone | Fixed at UTC+8 |
| Works alone | Lock screen, home screen, clock, settings, Wi-Fi, updates from this repository |
| Needs an EdgeWeave Hub | The app store, apps with data from the Hub, the borrowed network over Bluetooth, the rescue mode. **A device cannot be paired with a Hub of your own yet** |
| Weather | No source is set. Without one the home screen shows only the date |
| Not protected | Flash encryption and secure boot are off: a person who holds the device can read or replace what is on it |

There is no warranty; see [LICENSE](LICENSE). A failed update goes back by itself (below), but you install at your own risk.

In v0.3.25, if both Internet checks fail while Wi-Fi has an IP, a new app request can use available 4G or a borrowed link when a request to the same URL hit a transport error on that Wi-Fi connection less than 15 seconds ago. Other destinations still use Wi-Fi. When Wi-Fi has no IP, the usual borrowing rules apply.

## Install an update

On the device: **設定** (Settings), then **更新** (Update). The device looks for a newer version, shows it, downloads it and starts it again.
The battery should be above 30 %, or the cable plugged in.

The device takes a release only when all of this is true; otherwise it keeps the version it has:

- the signature was made with one of the two keys in the firmware that is running,
- the release is for this board,
- it is newer than the running version and than every version this device has confirmed,
- the size and the SHA-256 of the downloaded image are those of the signed file.

## Check a download yourself

A release has these files:

| File | What it is |
|---|---|
| `metalio-e-ink4-v<version>.bin` | The image |
| `metalio-e-ink4.release` | A signed text file: board, version, size, SHA-256 and address of the image, and the commits it was built from |
| `metalio-e-ink4.first` | Signed text: the four files of a first installation, with the place, size and SHA-256 of each |
| `metalio-e-ink4-v<version>-bootloader.bin`, `-partitions.bin`, `-otadata.bin` | The boot program, the partitions and the blank boot records of a first installation; an update does not need them |
| `SHA256SUMS` | The SHA-256 of every other file |
| `LICENSE`, `NOTICE`, `THIRD-PARTY-NOTICES.txt` | The terms; pass them on together with an image |

With Python 3.9 or newer and `openssl`:

```sh
git clone https://github.com/edgeweave-labs/edgeweave-metalio-firmware.git
cd edgeweave-metalio-firmware
python3 verify.py metalio-e-ink4.release metalio-e-ink4-v<version>.bin
```

[`verify.py`](verify.py) checks the signature against [`keys.txt`](keys.txt), then the size and the SHA-256 of the image. It prints `OK` and ends with exit code 0, or says what is wrong and ends with 1.

By hand, only the hash: `sha256sum metalio-e-ink4-v<version>.bin` has to print the value in the line `sha256` of the signed file. This finds a damaged download. It does not tell you who made the file; the signature does.

The signature is ECDSA P-256 over the SHA-256 of everything before the line `signature`; that line holds r and s, 32 bytes each, in hex.

## Go back

The version before the update stays on the device until the next update.

- **Right after an update** the new version is on trial. The page that asks has two buttons: **繼續用** keeps the new version, **退回舊版** starts the old one again.
- **A version that does not start, or that is restarted before it was confirmed,** goes back to the old one by itself.
- **After it was confirmed** the device installs nothing older, so that nobody can push an old version with a known hole. When a release turns out to be bad, we publish a new one with a higher number.
- **When nothing starts any more** the device needs a cable and a computer with the EdgeWeave platform, or its rescue mode and its Hub. The rescue mode (volume down pressed within five seconds of the start, and held for five) cannot update from this repository. So away from its Hub the device first shows a warning and wants the key held a second time, and a device that belongs to no Hub does not start it at all.

Going back to the system of the manufacturer needs a copy of that system and a cable. Neither is here.

## Privacy

The images contain no Wi-Fi names, passwords, keys or addresses of anybody's Hub. To look for an update the device asks github.com, which sees the address of your network, as with every download. On Wi-Fi, the device also checks from time to time whether the Internet can be reached: each check sends one HTTPS HEAD request with no app data to each of two public addresses, `www.google.com` (Google) and `cp.cloudflare.com` (Cloudflare). They see the address of your network too. The device sends no other data to us.

## License

EdgeWeave for Metalio E-Ink 4 (unofficial) is available under the [PolyForm Noncommercial License 1.0.0](LICENSE): you may use, change and pass it on for any noncommercial purpose. For commercial use, please ask EdgeWeave Labs for a separate license.

Parts by other authors keep their own licenses, listed in [THIRD-PARTY-NOTICES.txt](THIRD-PARTY-NOTICES.txt). Pass on [NOTICE](NOTICE) and that file together with an image.

## Help and security

- Something does not work: open an issue, with the version (**設定**, then **關於**) and what you did.
- A security problem: please not in an issue, see [SECURITY.md](SECURITY.md).
- You want to send a change: see [CONTRIBUTING.md](CONTRIBUTING.md).
