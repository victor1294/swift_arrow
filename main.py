import time

from courier import auth
from courier import cache
from courier import parcels
from courier import responses
from courier.database import parcels_load, parcels_save
from courier.indexes import for_indexes


def parcel_format(parcel):

    return (
        f"{parcel["tracking_code"]}  |  "
        f"{parcel["sender"]} -> {parcel['receiver']} | "
        f"{parcel['origin']} -> {parcel['destination']} | "
        f"{parcel['status']} | "
        f"{parcel['weight_kg']} kg | "
        f"shipped {parcel['date_shipped']}"

    )

def show_parcel(parcel):
    # one parcel

    print(parcel_format(parcel))

def for_request(
    command,
    user,
    parcels_list,
    code_index,
    city_index,
    status_index
):
    # proce request from a user

    parts = command.strip().split()

    if not parts:
        return responses.for_bad_request(
            "slip cannot be read"
        )
    action = parts[0].upper()
    # check if command is allowed


    if action not in ["GET", "POST", "PUT", "DELETE"]:
     return responses.for_bad_request(
        "i cannot read this slip "
        "use GET, POST, PUT OR DELETE"
    )




    # ------------------------------------------------
    # GET ONE PARCEL
    # GET parcel SA-4861163-AY
    # ------------------------------------------------


    if (
        action == "GET" and len(parts) == 3 and parts[1].lower() == "parcel"
     ):

       code = parts[2]

       start = time.perf_counter()

       parcel = parcels.get_parcel(
            code,
            code_index
        )

       elapsed = (
            time.perf_counter() - start
        ) * 1000

       if parcel is None:
            return responses.for_not_found(
                f"There is no parcel {code}."
            )

       show_parcel(parcel)

       return responses.for_created(
            f"Found in {elapsed:.3f} ms."
        )


    # ------------------------------------------------
    # GET PARCELS TO CITY
    # GET parcels to Kano
    # ------------------------------------------------   

    if (
        action == "GET"
        and len(parts) >= 4
        and parts[1].lower() == "parcels"
        and parts[2].lower() == "to"
    ):

        city = " ".join(parts[3:])

        cache_key = f"city:{city.lower()}"

        
        cached = cache.get(cache_key)

        if cached is not None:

            for parcel in cached["parcels"]:
                show_parcel(parcel)

            return responses.success(
                f"{len(cached['parcels'])} parcels found "
                f"in {cached['time']:.3f} ms "
                "(from the tray)."
            )

        
        start = time.perf_counter()

        result = parcels.get_parcels_by_city(
            city,
            city_index
        )

        elapsed = (
            time.perf_counter() - start
        ) * 1000

        for parcel in result:
            show_parcel(parcel)

        # Store result in tray
        cache.put(
            cache_key,
            {
                "parcels": result,
                "time": elapsed
            }
        )

        return responses.for_created(
            f"{len(result)} parcels found "
            f"in {elapsed:.3f} ms."
        )

    # ------------------------------------------------
    # GET PARCELS OUT FOR DELIVERY
    # ------------------------------------------------

    if (
        action == "GET"
        and len(parts) >= 3
        and parts[1].lower() == "parcels"
        and parts[2].lower() == "out"
    ):

        result = parcels.get_parcels_by_status(
            "out for delivery",
            status_index
        )

        for parcel in result:
            show_parcel(parcel)

        return responses.for_created(
            f"{len(result)} parcels found."
        )

    # ------------------------------------------------
    # POST NEW PARCEL
    # ------------------------------------------------

    if action == "POST":

        print()
        print("Enter the new parcel information.")

        tracking_code = input(
            "Tracking code: "
        ).strip()

        if tracking_code in code_index:
            return responses.bad_request(
                "That tracking code already exists."
            )

        sender = input("Sender: ").strip()
        receiver = input("Receiver: ").strip()
        origin = input("Origin: ").strip()
        destination = input(
            "Destination: "
        ).strip()

        status = input(
            "Status: "
        ).strip()

        weight = input(
            "Weight (kg): "
        ).strip()

        date_shipped = input(
            "Date shipped: "
        ).strip()

        if not all([
            tracking_code,
            sender,
            receiver,
            origin,
            destination,
            status,
            weight,
            date_shipped
        ]):
            return responses.for_bad_request(
                "All parcel fields are required."
            )

        try:
            weight = float(weight)
        except ValueError:
            return responses.bad_request(
                "Weight must be a number."
            )

        new_parcel = {
            "tracking_code": tracking_code,
            "sender": sender,
            "receiver": receiver,
            "origin": origin,
            "destination": destination,
            "status": status,
            "weight_kg": weight,
            "date_shipped": date_shipped
        }

        parcels.add_parcel(
            parcels_list,
            new_parcel
        )

        if not parcels_save(parcels_list):
            return responses.for_bad_request(
                "The parcel could not be saved."
            )

        return responses.for_created(
            f"Parcel {tracking_code} was created."
        )

    # ------------------------------------------------
    # PUT UPDATE PARCEL
    # ------------------------------------------------

    if (
        action == "PUT"
        and len(parts) == 3
        and parts[1].lower() == "parcel"
    ):

        code = parts[2]

        parcel = parcels.get_parcel(
            code,
            code_index
        )

        if parcel is None:
            return responses.for_not_found(
                f"There is no parcel {code}."
            )

        print()
        print("Press ENTER to keep the existing value.")

        sender = input(
            f"Sender [{parcel['sender']}]: "
        ).strip()

        receiver = input(
            f"Receiver [{parcel['receiver']}]: "
        ).strip()

        origin = input(
            f"Origin [{parcel['origin']}]: "
        ).strip()

        destination = input(
            f"Destination [{parcel['destination']}]: "
        ).strip()

        status = input(
            f"Status [{parcel['status']}]: "
        ).strip()

        weight = input(
            f"Weight [{parcel['weight_kg']}]: "
        ).strip()

        date_shipped = input(
            f"Date shipped [{parcel['date_shipped']}]: "
        ).strip()

        if weight:
            try:
                weight = float(weight)
            except ValueError:
                return responses.for_bad_request(
                    "Weight must be a number."
                )

        updates = {
            "sender": sender,
            "receiver": receiver,
            "origin": origin,
            "destination": destination,
            "status": status,
            "weight_kg": weight,
            "date_shipped": date_shipped
        }

        parcels.update_parcel(
            parcel,
            updates
        )

        if not parcels_save(parcels_list):
            return responses.bad_request(
                "The parcel could not be updated."
            )

        # Clear old cached answers
        cache.clear()

        return responses.for_created(
            f"Parcel {code} was updated."
        )

    # ------------------------------------------------
    # DELETE PARCEL
    # ------------------------------------------------

    if (
        action == "DELETE"
        and len(parts) == 3
        and parts[1].lower() == "parcel"
    ):

        # Check the user's role
        if not auth.can_delete(user):
            return responses.for_forbbiden(
                "Clerks may not delete parcels. "
                "Only the Station Master can delete."
            )

        code = parts[2]

        removed = parcels.del_parcel(
            parcels_list,
            code
        )

        if removed is None:
            return responses.for_not_found(
                f"There is no parcel {code}."
            )

        if not parcels_save(parcels_list):
            return responses.for_bad_request(
                "The parcel could not be deleted."
            )

        # Existing cached results may now be outdated
        cache.clear()

        return responses.for_created(
            f"Parcel {code} was deleted."
        )

    # ------------------------------------------------
    # Unknown command format
    # ------------------------------------------------

    return responses.for_bad_request(
        "I cannot read this slip."
    )


def main():
    """Run the Swift Arrow tracking window."""

    print("==============================================")
    print("     SWIFT ARROW COURIERS - TRACKING WINDOW")
    print("==============================================")

    # ---------------------------------------------
    # LOGIN
    # ---------------------------------------------

    username = input("Username: ").strip()
    password = input("Password: ").strip()

    user = auth.login(
        username,
        password
    )

    if user is None:
        print(
            responses.for_unauthoried(
                "Invalid username or password."
            )
        )
        return

    print(
        responses.for_created(
            f"Welcome, {user['username']} "
            f"({user['role']})."
        )
    )

    # ---------------------------------------------
    # LOAD THE PARCEL LEDGER
    # ---------------------------------------------

    parcel_data = parcels_load()

    # ---------------------------------------------
    # BUILD THE INDEXES
    # ---------------------------------------------

    (
        code_index,
        city_index,
        status_index
    ) = for_indexes(parcel_data)

    print()
    print("Available commands:")
    print("GET parcel <code>")
    print("GET parcels to <city>")
    print("GET parcels out")
    print("POST parcel")
    print("PUT parcel <code>")
    print("DELETE parcel <code>")
    print("CLOSE")
    print()

    # ---------------------------------------------
    # MAIN WINDOW LOOP
    # ---------------------------------------------

    while True:

        command = input("Pass slip: ").strip()

        if command.upper() == "CLOSE":

            print(
                responses.for_created(
                    "Window closed."
                )
            )

            break

        reply = for_request(
            command,
            user,
            parcel_data,
            code_index,
            city_index,
            status_index
        )

        print(reply)


if __name__ == "__main__":
    main()
    
