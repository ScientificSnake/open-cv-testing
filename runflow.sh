#!/bin/bash
# start the venv !

echo "Starting the application..."

log_file=logs/$(date '+%Y-%m-%d')_app.log

log() {
    echo "$(date '+%Y-%m-%d %H:%M:%S') - $1" | tee -a $log_file
}


# Give it a second to spin up if needed
sleep 1


log "Activating virtual environment..."
python3 -m venv myenv

source myenv/bin/activate


log "Running main.py"
python3 main.py