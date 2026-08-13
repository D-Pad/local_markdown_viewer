#!/bin/bash


[[ -z "$1" ]] && {
    echo "Must provide file name" 
    exit 1
}


FILE=$(realpath "$1") || exit 1
[[ ! -f "$FILE" ]] && {
    echo "File not found"
    exit 1
}



start_server() {

    PORT=29000
    APP_DIR=~/.local/share/md-viewer

    
    cd $APP_DIR || exit 1 

    echo "Starting markdown viewer server on port $PORT" 
    
    nohup "$APP_DIR/.venv/bin/python" app.py $PORT >/dev/null 2>&1 &
    disown

    echo "Server started (PID $!)"
}


# Check to see if the server is already running or not
if ! ss -tlnp 2>/dev/null | grep -q ":$PORT "; then 
    start_server
fi


URL="http://localhost:$PORT/?file=$FILE"
echo "Opening $URL"


# For different browsers. Delete the ones that you don't want if you'd like.
# Otherwise, if you had more than one of these browsers installed, then 
# Brave takes precedent, followed by Firefox, then Chrome. 
BRAVE=$(which brave 2>/dev/null)
if [[ $BRAVE != "" ]]; then 
  brave "$URL" 
  exit 0
fi

FIREFOX=$(which firefox 2>/dev/null)
if [[ $FIREFOX != "" ]]; then 
  firefox "$URL"
  exit 0
fi 

CHROME=$(which chrome 2>/dev/null)
if [[ $CHROME != "" ]]; then 
  chrome "$URL" 
  exit 0
fi



