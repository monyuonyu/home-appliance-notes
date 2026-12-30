[日本語](README.md) | **English** | [简体中文](README.zh-CN.md)

# Talking to home appliances (Daikin, SwitchBot, Toshiba IoLIFE)

Notes on the protocols of some appliances, made to control them from programs of our own.
**Unofficial**, not affiliated with any of the makers, and an update of theirs may break things.

| Appliance | How | What was checked |
|---|---|---|
| [Daikin air conditioner](docs/daikin-dsiot.md) (Urusara X) | directly over the LAN, no authentication | reading and controlling, on one real unit |
| [SwitchBot](docs/switchbot.md) | the official cloud API v1.1 | on real devices; mostly where it differs from the official documents |
| [Toshiba air conditioner](docs/toshiba-iolife.md) (IoLIFE) | through Toshiba's cloud | reading, on a real unit. **Controlling hasn't been tried on one** |

Unless it says otherwise, this is what was seen on our own devices from July to December 2026. Other models and versions may differ.
**The notes themselves are in Japanese**; the tables of commands and values should be readable all the same.

## Tools

- `tools/daikin_snapshot.py`: saves every value of a Daikin unit and shows what changed since the last time. For finding unknown ones
- `tools/switchbot.py`: one signed call to the SwitchBot API

Both need nothing but Python's standard library.

## What we learned about finding out

- **Don't fill in a table by guessing.** A guess at Daikin's modes took "auto" for "cooling"
- **Change one thing, and compare before and after.** If nothing changed, you may be reading too little
- **Check even official documents on the real thing.** With SwitchBot, a listed command failed and an unlisted one worked

Use this only with your own devices, and never put IDs, passwords or tokens into code or anywhere public.

[MIT](LICENSE)
