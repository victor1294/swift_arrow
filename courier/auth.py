import hashlib

USER ={
    "oga_musty": {
        "password_hash": hashlib.sha256(
            "stationmaster1".encode()
        ).hexdigest(),

        "role": "Station Master"
    },

     "kemi_dispatch": {
            "password_hash": hashlib.sha256(
                "parcels4kemi".encode()
            ).hexdigest(),
    
            "role": "Clerk"
        },


      "ibrahim_K": {
                  "password_hash": hashlib.sha256(
                      "fastdelivery".encode()
                  ).hexdigest(),
          
                  "role": "Clerk"
              },

        "ngozi_front": {
                    "password_hash": hashlib.sha256(
                        "desk2026".encode()
                    ).hexdigest(),
            
                    "role": "Clerk"
                },      
}




def hash_password(password):


    return hashlib.sha256(
        password.encode()
    ).hexdigest()

def login(username, password):
    # verify username and password

    user = USER.get(username)

    if user is None:
        return None

    entered_hash = hash_password(password)

    if entered_hash != user["password_hash"]:
        return None

    return {
        "username": username,
        "role": user["role"]
    }

def who_del(user):
    return user["role"] == "Station Master"

    