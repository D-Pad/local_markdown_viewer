# Markdown Viewer
This webpage lets you locally view Github style Markdown documents. Setup 
instructions are defined below.

![App Example](./setup_files/md.png)

## Install Script
After cloning the repo, `cd` into the directory then run the installation 
script. **Example:**
```bash 
git clone https://github.com/D-Pad/local_markdown_viewer.git md
cd md 
./setup_files/install.sh
```

## Manual Installation
Clone this repo and move it into into `~/.local/share/md-viewer`. Move the 
markdown_viewer script into `~/.local/share/bin`
```bash
git clone https://github.com/D-Pad/local_markdown_viewer.git md
mv md ~/.local/share/md-viewer
[[ ! -d ~/.local/share/bin ]] && mkdir ~/.local/share/bin
mv setup_files/markdown_viewer.sh ~/.local/share/bin/markdown_viewer
```

Add the new directory to `$PATH` if it's not already on there. 

Next, move the desktop file into 
`~/.local/share/applications/md-viewer.desktop`
```bash
mv setup_files/md-viewer.desktop ~/.local/share/applications/md-viewer.desktop
```

Now it's time to let the PC know to open markdown files with this app. Run the 
following commands to do so.
```bash 
update-desktop-database ~/.local/share/applications
xdg-mime default md-viewer.desktop text/markdown
xdg-mime default md-viewer.desktop text/x-markdown
```

Verify that setting the default app worked.
```bash 
xdg-mime query default text/markdown
```

It should print `md-viewer.desktop`

## Usage 
After installation, your PC should associate **.md** files with md-viewer. Then
you should be able to simply double click on any Markdown document to have it 
open in a browser tab.

Alternatively, if you have `~/.local/share/bin` then you can simply run 
```bash 
markdown_viewer /path/to/your/md/doc
```

