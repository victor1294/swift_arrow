OKEY = 200
CREATED = 201
BAD_REQUEST = 400
UNAUTHORIED = 401
FORBIDDEN = 403
NOT_FOUND = 404


def for_response(code, message):
    return f"{code} - {message}"


def for_okey(message):
    return for_response(OKEY, message)

def for_created(message):
    return for_response(CREATED, message)

def for_bad_request(message):
    return for_response(BAD_REQUEST, message) 

def for_unauthoried(message):
    return for_response(UNAUTHORIED, message)

def for_forbbiden(message):
    return for_response(FORBIDDEN, message)

def for_not_found(message):
    return for_response(NOT_FOUND, message)