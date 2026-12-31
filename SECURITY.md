# Security policy

## Reporting a vulnerability

Please do not open a public issue for a security problem. Report it privately:

- on GitHub, use **Security > Report a vulnerability** (private vulnerability reporting) of this repository, or
- if that is not available, ask a maintainer for a private channel in an issue that does not describe the problem.

Include what you found, how to reproduce it, which version you used, and what you think the impact is. You will get an answer when a maintainer has looked at it;
the project does not promise a response time yet. Please give us a reasonable time to fix a problem before you publish it.

## What is protected, and what is not

- **Releases are signed.** The device installs a release from this repository only when it was signed with one of the two keys whose public halves are in its firmware (and in [keys.txt](keys.txt)).
  Somebody who takes over this repository cannot make a device install another image. They can hold back updates.
- **No going down.** A device installs nothing older than the newest version it has confirmed.
- **The private keys are not on GitHub.** The second key is kept apart from the first and replaces it when the first is lost or was misused.
- **The Hub of a device is trusted.** A device that belongs to a Hub also takes firmware from that Hub, without this signature.
- **On your own network the connection to a Hub is not encrypted.** Both sides prove who they are with a key of the device, but somebody who can listen on that network can read the traffic.
- **What is on the device is not encrypted.** Flash encryption and secure boot are off. A person who holds the device can read the stored Wi-Fi passwords and keys, or replace the firmware.
- **Apps are sandboxed.** An app runs in a Lua sandbox without access to files, the network or the system, except through the capabilities it declares.

## Supported versions

Only the newest release gets fixes.
All releases so far are previews.
