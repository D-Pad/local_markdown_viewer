#!/bin/bash 


PATH_NAME="test_app"  # "md-viewer"
ROOT_DIR="$HOME/.local/share"
INSTALL_DIR="$ROOT_DIR/$PATH_NAME"


if [[ ! -d "$INSTALL_DIR" ]]; then
    echo -e "Installing files to $INSTALL_DIR"
    mkdir "$INSTALL_DIR" || exit 1
fi


[[ "$(pwd | tr '/' ' ' | awk '{print $NF}')" == 'setup_files' ]] && cd ..


if [[ ! -f "$ROOT_DIR/bin/markdown_viewer" ]]; then 
    cp ./setup_files/markdown_viewer.sh "$ROOT_DIR/bin/markdown_viewer" || \
        (echo "Could not move launch script to $ROOT_DIR/bin" && exit 2)

else 
    echo -e "\e[1;33m$ROOT_DIR/bin/markdown_viewer already exists\e[0m"

fi


DESKTOP_FILE="$ROOT_DIR/applications/md-viewer.desktop"
if [[ ! -f "$DESKTOP_FILE" ]]; then 
    cp ./setup_files/md-viewer.desktop "$DESKTOP_FILE" || \
        (echo "Could not move .desktop file to $DESKTOP_FILE" && exit 3)

else 
    echo -e "\e[1;33m$DESKTOP_FILE already exists\e[0m"

fi


cp app.py "$INSTALL_DIR/app.py" || exit 4
cp requirements.txt "$INSTALL_DIR/requirements.txt" || exit 5
cp README.md "$INSTALL_DIR/README.md" || exit 6
cp -r templates "$INSTALL_DIR/templates" || exit 7
cp -r static "$INSTALL_DIR/static" || exit 8


# Setup python environment 
cd "$INSTALL_DIR" || exit 9
python -m venv .venv || exit 10
.venv/bin/pip install -r requirements.txt || exit 11


MIME_TYPE="$(xdg-mime query default text/markdown)"
if [[ ! "$MIME_TYPE" == "md-viewer.desktop" ]]; then 
    update-desktop-database ~/.local/share/applications
    xdg-mime default md-viewer.desktop text/markdown
    xdg-mime default md-viewer.desktop text/x-markdown
fi


echo -e "\e[1;32mInstallation complete\e[0m"


