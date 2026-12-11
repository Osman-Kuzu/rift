# rift

A saved email can hide what the link is asking for. rift reads the file and names the host and the ask. It does not open the link.

```
python rift.py email.txt
```

```
Please reset your password.
https://accounts.example/reset?id=1
```

```
rift: 1 host
accounts.example
asks: password reset
```

The asks it names are password reset, login (`sign in`, `log in`, `verify your account`), payment (`invoice`, `payment`, `billing`), and download (`download`, `attachment`). A file with no link prints `rift: no links` and `asks: none named`.

```
python -m unittest test_rift.py
```

Standard library only.

What is not built yet is in [ROADMAP.md](ROADMAP.md): comparing the visible link text with the actual host, and reading `.eml` headers instead of only the body.
