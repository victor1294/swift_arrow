from . import cache



def get_parcel(code, code_index):
    # use tracking code to get onr parcel

    return code_index.get(code)

def get_parcel_through_city(city, city_index):

    return city_index.get(city.lower(), [])

def get_by_status(status, status_index):
    # let's get with status

    return status_index.get(status.lower(), [])


def update_parcel(parcel, update):
    # update the supplied field of a parcel

    for field, value in update.items():

        if value != "":
            parcel[field] = value

def del_parcel(parcels, code):

    for index, parcel in enumerate(parcels):


      if parcel["tracking_code"] == code:
         return parcels.pop(index) 

    return None           