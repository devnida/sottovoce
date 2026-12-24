# Contributing to Sottovoce

Sottovoce is a restyle of [ZapFast](https://github.com/crmne/zapfast). Changes
to the look belong here. New messaging features and protocol fixes belong in
ZapFast, where everyone benefits from them.

Look at the interface without a WhatsApp account:

```sh
cargo run --features demo -- --demo
```

Before opening a pull request:

```sh
cargo fmt --all --check
cargo clippy --locked --features demo
cargo test --locked --features demo
```

- Never include real chats, phone numbers or names, in screenshots or in tests.
- Keep internal names (`zapfast` in folders, the command, the keyring entry):
  changing them would unlink existing accounts.
- [AGENTS.md](AGENTS.md) describes the architecture and [DEMO.md](DEMO.md) the
  demo pages.
