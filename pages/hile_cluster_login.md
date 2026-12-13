---
title: HILE cluster login
---

[Back to Main Page: Joonas Nättilä](/)

# HILE cluster login

This is a short tutorial to help set up a computing account at the University of Helsinki's computing cluster. The guide is only relevant for UH students and staff.

As a very first step, you need to ask your group leader to add you to the cluster user group. After that is done, you can follow these steps to log in.

---

## Preliminary steps

First, you need to log in to the `turso` cluster at least once to initialize your home directory structure:

```bash
ssh -YA username@turso.cs.helsinki.fi
```
where `username` needs to be replaced by your university account name. The password is your standard university one. The connection only works within the university's eduroam network, i.e., you have to be physically on campus. If you are greeted with the turso terminal, you can continue to the next step.

If you want to connect from outside the university, you need to first jump through, e.g., `melkinpaasi.cs.helsinki.fi`. Tips for how to automate this are given below.

---

## SSH keys for easier login

Next, you need to identify your machine and update the SSH public keys on the gateway hosts.
This step needs to be done only once per machine that you will use to log in (or jump to other machines).

First, generate an SSH key pair (if you don't already have one). In your own machine's home directory (i.e., `~/`), run

```bash
mkdir .ssh
ssh-keygen -t rsa
```
and press enter for the default suggested directory and for the passphrase (i.e., leave it empty).

The command generates
- `.ssh/id_rsa` private SSH key
- `.ssh/id_rsa.pub` public SSH key (for sharing)

In order to whitelist your computer, you need to copy the `id_rsa.pub` key to the host machines and update the SSH agent. In practice,

```bash
ssh-add
ssh-copy-id username@melkinpaasi.cs.helsinki.fi
ssh-copy-id username@turso.cs.helsinki.fi
```
---

## SSH shortcut in your .ssh/config

One final touch is to configure your own SSH connections to include `hile` as a known host. This step needs to be done only once per machine that you will use to log in to `hile`.

Append to your own machine's `~/.ssh/config` (or create the directory and file if they do not exist)

```ssh
Host turso
    HostName turso.cs.helsinki.fi
    User username
    IdentityFile ~/.ssh/id_rsa
    ProxyJump username@melkinpaasi.cs.helsinki.fi
Host hile
    HostName hile01.it.helsinki.fi
    User username
    IdentityFile ~/.ssh/id_rsa
    ProxyJump username@melkki.cs.helsinki.fi
```
and replace `username` with your university account name (note that it appears in 4 places here).

After this, you should be able to connect to `hile` from your own machine with

```bash
ssh hile
```

Once logged in, continue with [installing runko on HILE](installing_runko_on_hile.html).
