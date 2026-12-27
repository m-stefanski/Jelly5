# JellyMS

[Jelly5](https://github.com/02dnot/Jelly5) with extra features, under its own name so both can be installed. Not an official Jelly5 build.

## Build

The toolchain is Jelly5's; what to install first is in the main README under Building. On macOS:

    git clone -b jellyms https://github.com/m-stefanski/Jelly5.git jellyms && cd jellyms
    scripts/setup-toolchain.sh                      # once
    eval "$(scripts/setup-toolchain.sh --env)"
    JELLY5_VARIANT=jellyms "$(brew --prefix)/bin/bash" app/scripts/build.sh --release

The result is `app/build/app/JellyMS-<version>.zip`. On Linux, run `app/scripts/build.sh` directly. `JELLY5_LOG_FILE=1` adds a diagnostic log on the console; releases are built without it.

## Install

As Jelly5 (main README), with the folder `PPSA99516` in `/data/homebrew/`. It has its own title ID, so an installed Jelly5 stays as it is, with its own accounts and settings.

## Branches

- `main`: upstream's, never committed to.
- `fix/*`, `feature/*`: one topic each, from `main`; these go upstream as pull requests.
- `jellyms`: `main`, the topics and this folder.

## A new upstream version

    git fetch upstream && git fetch . upstream/main:main
    git switch jellyms && git merge main

## A release

The version is upstream's plus a number from the tags. Tag first, so the build tested is the one released:

    git tag v0.9.1-ms.1
    JELLY5_VARIANT=jellyms app/scripts/build.sh --release

Test it on the console, then push the tag and publish `JellyMS-0.9.1-ms.1.zip`. If the test fails, delete the tag. Any other build is called `-dev`.

`make_images.py` draws the wordmark and the backgrounds.
