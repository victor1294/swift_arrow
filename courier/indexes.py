




def for_indexes(parcels):
    # 

    code_index = {}
    city_index = {}
    status_index= {}

    for parcel in parcels:

        code = parcel["tracking_code"]
        city = parcel["destination"].lower()
        status = parcel["status"].lower()

        if city not in city_index:
            city_index[city] = []


        city_index[city].append(parcel)

        if status not in status_index:
            status_index[status] = []

            status_index[status].append(parcel)


        return code_index, city_index, status_index 

    