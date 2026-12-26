import streamlit as st
from datetime import date,timedelta
import pandas as pd
st.title("Hostel  holidays transport reminder!")
holidays_df=pd.read_csv("holidays.csv")
trains_df=pd.read_csv("trains.csv")
for index, row in holidays_df.iterrows():#iterrows=Simple ga: iterate over rows (prathi row meeda loop veyadam)
    start_date = pd.to_datetime(row["start_date"]).date()#. Daaniki direct ga 60 days minus cheyalemu, so pd.to_datetime(...).date() daanini real calendar date ga marchuthundhi.
    booking_open = start_date - timedelta(days=60)#Aa holiday date nunchi 60 days venakki velli, IRCTC booking open ayye date ni calculate chesthundhi.
    st.write(row["Holiday"], "— Booking opens on:", booking_open)#Holiday peru and aa booking date ni screen meeda print chesthundhi.
    days_left = (booking_open - date.today()).days#Ikkada date.today() eroju date isthundhi. Last lo .days pedithe aa gap oka clean number la—like 15 or -5—vasthundhi
    if days_left > 0:
        st.info(f"{days_left} days left to book")
    elif days_left==0:
        st.info("brroooooooooo today is the holday when wil u book")    
    else:
        st.warning("u cant go to home stay at hostel!")

    day_name = start_date.strftime("%a")#Ikkada "%a" ante 3-letter weekday name isthundhi—manam trains.csv lo kuda alage rasam kabatti exact match avuthundhi
    available_trains = trains_df[
       (trains_df["Route"] == "KPD-SC") &
        (trains_df["Days"].str.contains(day_name))
    ]
    st.dataframe(available_trains, hide_index=True)

    #trains_df["Days"] anedhi oka single word kaadhu, adi mottham column
    #Literally "Indhulo day_name undha?" ani check chesthundhi.

    booking_url = f"https://www.confirmtkt.com/rbooking-d/trains/from/KPD/to/SC/{start_date.strftime('%d-%m-%Y')}"
    st.link_button("Check Tickets on ConfirmTkt", booking_url)
    st.divider()#Prathi holiday section madhya oka neat horizontal line ravadaniki,
    end_date=pd.to_datetime(row["end_date"]).date()#text ni data lo ki marchukoni maali maanki visthadhi
    return_day = end_date.strftime("%a")
    return_trains=trains_df[
        (trains_df["Route"]=="SC-KPD")&
        (trains_df["Days"].str.contains(return_day))

    ] 
    # paina vunna block oka retun ki kudha data frame vesasi
    st.write("return to hostel on :",end_date)
    st.dataframe(return_trains,hide_index=True)
    return_url=f"https://www.confirmtkt.com/rbooking-d/trains/from/SC/to/KPD/{end_date.strftime('%d-%m-%Y')}"
    st.link_button("Check Return Tickets", return_url)

    st.divider()
