
def handle_quality_check_error(error_message):
    error_code = error_message["error"]
    match error_code:
        case "QA_ERROR1":
            error_message["location"] = "Line 2 in Sector 2"
            error_message["error_cause"] = "Hole in the packagaking"
            error_message["profession"] = "No specific profession needed"
            error_message["recommended_action_1"] = "Check machine state -> if on, turn it off"
            error_message["recommended_action_2"] = "Rewrap the packet, note: if the shape is problematic, make sure the film is stretched less"
            error_message["recommended_action_3"] = "Ship it to the track with other packets or continue process as normal"
        case "QA_ERROR2":
            error_message["location"] = "Line 1 in Sector 4"
            error_message["error_cause"] = "Uncorrect packaking closing or opening"
            error_message["profession"] = "No specific profession needed"
            error_message["recommended_action_1"] = "Check machine state -> if on, turn it off"
            error_message["recommended_action_2"] = "Add an extar layer of wrap so that the loose end is covered"
            error_message["recommended_action_3"] = "With heat make sure the extra layer is sealed to the packet"
    return error_message
    
    
    
 