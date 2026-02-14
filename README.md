This is a development server. Do not use it in a production deployment.

Paths:
192.168.0.101:5000


/                                                           Check if server is running

/errors/send_error                                          Send error to the server

/errors/get_errors                                          Get all the active errors

/errors/deactivate_error/<error_file_name>                  Send info that error has been taken cared of

/errors/wait_for_error                                      Updator that checks if new error occurs