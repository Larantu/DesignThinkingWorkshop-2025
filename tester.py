import requests, time

url = "http://192.168.0.101:5000/errors/send_error"



error_data = [{
    "machine":"OMC-V 93733",
    "location":"Line 2 in Sector 3",
    "error": "ELEC_ERROR2",
    "error_cause":"Undervoltage in motor 1",
    "profession":"Electrician",
    "recommended_action_1":"Ensure that the machine has stopped by cutting the machine's power.",
    "recommended_action_2":"Check that nothing is preventing the motor from spinning.",
    "recommended_action_3":"Check for a blown fuse. At the same time you should check that all wires are connected properly.",
    "recommended_action_4":"Restore the power and try to start the machine. If the same problem occurs an electrician is needed to proceed a full inspection of electrical components of the machine."
}]




for i in range(len(error_data)):
    response = requests.post(url, json=error_data[i], headers={"X-API-KEY": "fghq38fq9g38frb9q2f9qpfh9q8"})
    time.sleep(45)


print("Server response:", response.text, response.status_code)

