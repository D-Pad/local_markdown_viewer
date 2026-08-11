from pathlib import Path
from flask import Flask, render_template, request, jsonify, redirect, url_for
from pathlib import Path
from sys import argv
import sqlite3


app = Flask(__name__)


class SystemCache:

    def __init__(self) -> None:
        
        self._CACHE_NAME =".local_cache.pkl"            

        # Initial database setup operation
        self._DB_TABLE_NAME="file_names"

        table_q = "SELECT name FROM sqlite_master WHERE type='table';"
        tables = self.execute_fetch_query(table_q) 

        if len(tables) == 0 or self._DB_TABLE_NAME not in tables[0]:  
            create_table_query = f"""
            CREATE TABLE IF NOT EXISTS {self._DB_TABLE_NAME} (
                file_path TEXT UNIQUE PRIMARY KEY
            );
            """
            self.execute_insert_query(create_table_query)

        self.update_file_paths_in_cache()
        self.existing_files = self.get_file_paths()

        self.current_file_path = ""

    # Query execution helper methods 
    def execute_insert_query(self, query: str, params=()):
        conn, cursor = self.get_db_connection()
        cursor.execute(query, params)
        conn.commit() 
        conn.close()

    def execute_fetch_query(self, query):
        conn, cursor = self.get_db_connection()
        rows = cursor.execute(query).fetchall()
        conn.close() 
        return rows

    def update_file_paths_in_cache(self):
        """
        Remove any files from the cache if they no longer exist
        """
        file_names = self.get_file_paths()

        for fn in file_names:
            fp = fn[0]
            if not Path(fp).exists():
                self.delete_file_path(fp)

    def get_db_connection(self):
        conn = sqlite3.connect('md-viewer.db')
        return conn, conn.cursor()

    def get_file_paths(self):
        table_q = f"SELECT * FROM {self._DB_TABLE_NAME};"
        tables = self.execute_fetch_query(table_q) 
        return [i[0] for i in tables]

    def add_file_path(self, file_name: str) -> bool:
        """
        Returns True if insert was successful and False if not 
        """
        query = f"INSERT INTO {self._DB_TABLE_NAME} (file_path) VALUES (?);"
        
        tables = self.get_file_paths()
        if file_name not in tables:
            self.execute_insert_query(query, (file_name,))
            return True 
        else:     
            return False

    def delete_file_path(self, file_name: str):
        query = f"DELETE FROM {self._DB_TABLE_NAME} WHERE file_path = ?;"
        params = (file_name,)
        self.execute_insert_query(query, params)


APP_CACHE = SystemCache()


###############################################################################
# -------------------------------- ROUTES ----------------------------------- #
###############################################################################
@app.route("/")
def index():
   
    file_path = request.args.get("file")
    home_str = str(Path.home())
    existing_files = [
        i.replace(home_str, '') for i in APP_CACHE.get_file_paths()
    ] 

    if file_path is None and APP_CACHE.current_file_path == "":
        
        default_md = ""
        with open("README.md") as file:
            default_md = file.read()

        return render_template(
                "index.html", 
                previous_files=existing_files,
                filename="README.md",
                markdown=default_md,)

    elif file_path is not None and APP_CACHE.current_file_path == "": 

        if home_str not in file_path:
            file_path = f"{home_str}{file_path}"
 
        APP_CACHE.current_file_path = file_path 
        return redirect(url_for("index"))

    path = Path(APP_CACHE.current_file_path).expanduser().resolve()

    if not path.is_file():
        return f"File not found: {path}", 404

    try:
        markdown = path.read_text(encoding="utf-8")
    except OSError as e:
        return f"Unable to read file: {e}", 500

    if APP_CACHE.add_file_path(str(path)):
        APP_CACHE.update_file_paths_in_cache()

    APP_CACHE.current_file_path = ""

    return render_template(
        "index.html",
        markdown=markdown,
        filename=str(path),
        previous_files=existing_files
    )


@app.route("/paths")
def get_existing_paths():
   
    home_path = str(Path.home())
    existing_paths = [
        i.replace(home_path, '') 
        for i in APP_CACHE.get_file_paths()
    ]
    return jsonify(sorted(existing_paths))


@app.route("/markdown")
def get_new_md_document():
    
    file_path = request.args.get("file")
    home_str = str(Path.home())
    
    if home_str not in file_path:
        file_path = f"{home_str}{file_path}"
    
    path = Path(file_path).expanduser().resolve()

    response = {
        "filePath": file_path,
        "text": None 
    }
    
    if Path(path).exists():
        with open(path) as file:
            response['text'] = file.read()

    return jsonify(response)


if __name__ == "__main__":
    
    args = argv[1:] 
    
    port = None 
    if len(args) > 0 and args[0].isnumeric():
        port = int(args[0])     

    app.run(host="127.0.0.1", port=port)


