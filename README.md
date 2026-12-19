# Ink Music download providers

Ink Music reads a signed directory of optional FLAC sources. The [v2 directory](v2/providers.json) includes Netlabels, Live Music Archive, blocSonic, Wikimedia Commons and Community Audio. Installation gives a provider permission to receive song details when a download needs it. Turning a provider off pauses requests. Removing it clears the local choice. Neither action removes saved music.

## Contributing

Edit `v2/providers.json` and include the service's download permissions, privacy terms, and a public test recording in your proposal. A maintainer reviews each change before signing. Keep credentials, executable code, and private endpoints out of the directory.

The directory uses schema 1. The integer version must increase for each release. Each entry has a unique lowercase ID, a name, a description and a native adapter. The `netlabels` and `etree` adapters use the corresponding Internet Archive collections. Their `results` setting limits metadata lookups to 1–5 per search.

An Echo-compatible service uses an ID starting with `echo-`, adapter `echo` and a public HTTPS base URL in `endpoint`. Its manifest must advertise search and stream resources and explicitly allow downloads. An endpoint change requires a new install. The service must permit saving permanent copies. An example entry follows.

```json
{
  "id": "echo-example",
  "name": "Example",
  "description": "Artist-authorized recordings",
  "adapter": "echo",
  "endpoint": "https://music.example.org"
}
```

New protocols require a reviewed native adapter in Ink Music.

## Signing a release

1. Review the diff, increment the version and run `python3 sign.py` on the signing machine. The script signs the exact UTF-8 bytes of `providers.json` using ECDSA P-256 and SHA-256. The private key lives outside the repository. Keep a secure backup. Key rotation requires an app update.
2. Copy `v2/directory.json` to the app's `core/src/jvmMain/resources/ink-providers.json` for the next bundled release. Run `:core:jvmTest` and the desktop and Android builds. Confirm the bundle and feed are identical.
3. After approval, publish both JSON files under `v2/` on the main branch of `inkappdev/ink-music-providers`. Clients check the signed directory on GitHub when requested or at startup if daily checks are enabled. The client keeps its verified directory when an update fails.

The feed contains Base64 fields `payload` and `signature` and is limited to 64 KiB. Signatures use DER encoding. The directory does not host audio.

## Directory v2

Keep the root JSON files for older clients. The signing script targets `v2/`. The root feed continues to serve Netlabels and Live Music Archive.

The additional adapters are `commons` for public domain Wikimedia Commons FLAC files, `blocsonic` for matching tracks inside Creative Commons release ZIPs and `opensource-audio` for Creative Commons Community Audio recordings. Each is opt-in. Personal HTTPS folder settings stay on the user's device.
