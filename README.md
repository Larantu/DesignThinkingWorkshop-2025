This is a development server. Do not use it in a production deployment.

Paths:
192.168.0.101:5000


/                                                           check if server is running

/errors/send_error                                          send error to the server

/errors/get_errors                                          get all the active errors

/errors/deactivate_error/<error_file_name>                  send info that error has been taken cared of

/errors/wait_for_error                                      updator that checks if new error occurs