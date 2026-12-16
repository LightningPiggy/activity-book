#!/bin/sh
# One-time setup: fetch just the Lightning Piggy artwork the book uses, and create a Python environment.
set -e
cd "$(dirname "$0")"

# fetch <repo> <path patterns...>: a shallow, sparse clone that downloads only the listed paths
fetch() {
  repo=$1; shift
  if [ -d "repos/$repo" ]; then
    echo "Updating $repo"
    git -C "repos/$repo" sparse-checkout set --no-cone "$@"
    git -C "repos/$repo" pull -q --depth 1
  else
    echo "Fetching artwork from $repo"
    git clone -q --depth 1 --filter=blob:none --no-checkout "https://github.com/LightningPiggy/$repo.git" "repos/$repo"
    git -C "repos/$repo" sparse-checkout set --no-cone "$@"
    git -C "repos/$repo" checkout -q
  fi
}

mkdir -p repos
fetch website "/public/images/mascot.png" "/public/images/characters/"
fetch LightningPiggyApp "/com.lightningpiggy.displaywallet/res/drawable-xhdpi/"
fetch lightning-piggy-mobile "/assets/images/lightning-bee.png" "/assets/images/lightning-whale.png" \
  "/assets/images/wise-owl.png" "/assets/images/lightning-cat.png"

if [ ! -d venv ]; then
  if command -v uv >/dev/null 2>&1; then
    uv venv -q -p 3.12 venv
    VIRTUAL_ENV="$PWD/venv" uv pip install -q pillow reportlab opencv-python-headless pymupdf numpy
  else
    python3 -m venv venv   # needs Python 3.10 or newer
    ./venv/bin/pip install -q pillow reportlab opencv-python-headless pymupdf numpy
  fi
fi
echo "Ready. Build the book with:  ./venv/bin/python book.py"
