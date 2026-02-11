from flask import Flask, request, jsonify
import json, os, datetime, glob, time
from assets.auth import require_api_key
from assets.quality_error_handler import handle_quality_check_error

app = Flask(__name__)

#---------------------------------------------------------------------------------------------------------------------------------
#Paths for error files

active_path = "errors/active/"
non_active_path = "errors/non-active/"

#--------------------------------------------------------------------------------------------------------------------------------
#Server status

@app.route("/", methods=["GET"])
def server():
    return jsonify({"status": "Running"}), 200

#----------------------------------------------------------------------------------------------------------------------------------
#Error handling

@app.route("/errors/send_error", methods=["POST"])
@require_api_key
def receive_data():
    data = request.get_json()

    if data == {}:
        print("Server recieved an empty file")
        return jsonify({"status": "Datafile was empty"}), 400
    
    timestamp = datetime.datetime.now().strftime("%Y%m%d_%H%M%S")
    data["timestamp"] = timestamp
    
    if data.get("error") in ["QA_ERROR1", "QA_ERROR2"]:
        data = handle_quality_check_error(data)

    with open(os.path.join(active_path, str(timestamp)+".json"), "w") as t:
        json.dump(data, t, indent=4)


    print("Received:", data)
    return jsonify({"status": "Ok"}), 200


@app.route("/errors/get_active_errors", methods=["GET"])
@require_api_key
def get_data():
    all_errors = []
    files = glob.glob(f"{active_path}*.json")

    try: 
        for i in sorted(files):
            with open(i) as file:
                all_errors.append(json.load(file))

        return jsonify(all_errors if all_errors != [] else {"status":"No errors found"}), 200
    
    except Exception as e:
        print(f"Error while handling files: {e}")
        return jsonify({"status": "Error while handling error-files"}), 500


@app.route("/errors/deactivate_error/<name>", methods=["POST"])
@require_api_key
def deactivate_data(name):
    if not os.path.exists(f"{active_path}{name}"):
        print(f"Server received an invalid file name")
        return jsonify({"status": "File was not found"}), 404

    try:
        os.rename(f"{active_path}{name}", f"{non_active_path}{name}")
    except Exception as e:
        print(f"Error while handling file: {e}")
        return jsonify({"status": "Error while handling error-file"}), 500  

    print(f"{name} has been moved to non active folder succesfully")
    return jsonify({"status": "Ok"}), 200



last_error_time = 0

@app.route("/errors/wait_for_error", methods=["GET"])
@require_api_key
def wait_for_error():
    global last_error_time
    last_error_time = time.time()

    time_limit = 60  # seconds
    start = time.time()

    while time.time() - start < time_limit:
        files = glob.glob(f"{active_path}*.json")
        if files:
            latest_file = max(files, key=os.path.getctime)
            latest_time = os.path.getctime(latest_file)

            if latest_time > last_error_time:
                with open(latest_file) as file:
                    data = json.load(file)
                return jsonify(data), 200
        time.sleep(1)
    return jsonify({"status": "No new errors found within the time limit"}), 200
#-----------------------------------------------------------------------------------------------------------------------------------------

if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)