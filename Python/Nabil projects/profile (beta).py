from tkinter import *
from tkinter import ttk,messagebox,filedialog
import os
import time
from tkcalendar import DateEntry

all_countries = [
    "Afghanistan",
    "Albania",
    "Algeria",
    "Andorra",
    "Angola",
    "Antigua and Barbuda",
    "Argentina",
    "Armenia",
    "Australia",
    "Austria",
    "Azerbaijan",
    "Bahamas",
    "Bahrain",
    "Bangladesh",
    "Barbados",
    "Belarus",
    "Belgium",
    "Belize",
    "Benin",
    "Bhutan",
    "Bolivia",
    "Bosnia and Herzegovina",
    "Botswana",
    "Brazil",
    "Brunei",
    "Bulgaria",
    "Burkina Faso",
    "Burundi",
    "Cabo Verde",
    "Cambodia",
    "Cameroon",
    "Canada",
    "Central African Republic",
    "Chad",
    "Chile",
    "China",
    "Colombia",
    "Comoros",
    "Congo",
    "Costa Rica",
    "Croatia",
    "Cuba",
    "Cyprus",
    "Czechia",
    "Democratic Republic of the Congo",
    "Denmark",
    "Djibouti",
    "Dominica",
    "Dominican Republic",
    "Ecuador",
    "Egypt",
    "El Salvador",
    "Equatorial Guinea",
    "Eritrea",
    "Estonia",
    "Eswatini",
    "Ethiopia",
    "Fiji",
    "Finland",
    "France",
    "Gabon",
    "Gambia",
    "Georgia",
    "Germany",
    "Ghana",
    "Greece",
    "Grenada",
    "Guatemala",
    "Guinea",
    "Guinea-Bissau",
    "Guyana",
    "Haiti",
    "Honduras",
    "Hungary",
    "Iceland",
    "India",
    "Indonesia",
    "Iran",
    "Iraq",
    "Ireland",
    "Italy",
    "Jamaica",
    "Japan",
    "Jordan",
    "Kazakhstan",
    "Kenya",
    "Kiribati",
    "Kuwait",
    "Kyrgyzstan",
    "Laos",
    "Latvia",
    "Lebanon",
    "Lesotho",
    "Liberia",
    "Libya",
    "Liechtenstein",
    "Lithuania",
    "Luxembourg",
    "Madagascar",
    "Malawi",
    "Malaysia",
    "Maldives",
    "Mali",
    "Malta",
    "Marshall Islands",
    "Mauritania",
    "Mauritius",
    "Mexico",
    "Micronesia",
    "Moldova",
    "Monaco",
    "Mongolia",
    "Montenegro",
    "Morocco",
    "Mozambique",
    "Myanmar",
    "Namibia",
    "Nauru",
    "Nepal",
    "Netherlands",
    "New Zealand",
    "Nicaragua",
    "Niger",
    "Nigeria",
    "North Korea",
    "North Macedonia",
    "Norway",
    "Oman",
    "Pakistan",
    "Palau",
    "Palestine",
    "Panama",
    "Papua New Guinea",
    "Paraguay",
    "Peru",
    "Philippines",
    "Poland",
    "Portugal",
    "Qatar",
    "Romania",
    "Russia",
    "Rwanda",
    "Saint Kitts and Nevis",
    "Saint Lucia",
    "Saint Vincent and the Grenadines",
    "Samoa",
    "San Marino",
    "Sao Tome and Principe",
    "Saudi Arabia",
    "Senegal",
    "Serbia",
    "Seychelles",
    "Sierra Leone",
    "Singapore",
    "Slovakia",
    "Slovenia",
    "Solomon Islands",
    "Somalia",
    "South Africa",
    "South Korea",
    "South Sudan",
    "Spain",
    "Sri Lanka",
    "Sudan",
    "Suriname",
    "Sweden",
    "Switzerland",
    "Syria",
    "Tajikistan",
    "Tanzania",
    "Thailand",
    "Timor-Leste",
    "Togo",
    "Tonga",
    "Trinidad and Tobago",
    "Tunisia",
    "Turkey",
    "Turkmenistan",
    "Tuvalu",
    "Uganda",
    "Ukraine",
    "United Arab Emirates",
    "United Kingdom",
    "United States",
    "Uruguay",
    "Uzbekistan",
    "Vanuatu",
    "Vatican City",
    "Venezuela",
    "Vietnam",
    "Yemen",
    "Zambia",
    "Zimbabwe"
]

def clean():
    all_data = [input_f_name,input_l_name,input_birth_day,g,input_country,input_address]
    for data in all_data:
        if data == g:
            data.set("none")
        elif data == input_address:
            data.delete("1.0","end")
        else:
            data.delete(0,"end")
    
    input_f_name.focus_set()

def profile():
    user_f_name = input_f_name.get()
    user_l_name = input_l_name.get()
    user_birth_day = input_birth_day.get()
    user_gender = g.get()
    user_country = input_country.get()
    user_address = input_address.get("1.0","end-1c")

    all_data = [user_f_name,
                user_l_name,
                user_birth_day,
                user_gender,
                user_country,
                user_address
            ]
    
    for check in all_data:
        if not check:
            messagebox.showerror(title="ERROR 404",message="The data is incomplete.")
            return

    directory = filedialog.askdirectory()
    full_directory = os.path.join(directory,"profile.txt")

    user_data = f"""

WELCOME TO MY PROFILE

Introdaction

My name is {user_f_name} {user_l_name}, I was born in {user_birth_day}, I currently live in {user_country}, and my address is {user_address}

Name : {user_f_name} {user_l_name}
birth day : {user_birth_day}
country : {user_country}
gender : {user_gender}
address : {user_address}

_______________________________
"""

    with open(full_directory,"a",encoding="UTF-8") as file:
        file.write(user_data)
    clean()
    messagebox.showinfo(title="your profile",message="your file is complete !")
    


root = Tk()
root.title("Data Entry Form")
root.geometry("650x500")

title = ttk.Label(root,text="Data Entry Form",font="Arial 30 bold",background="#00ffd9")
title.grid(row=0,column=0,padx=20,pady=20,columnspan=4,ipadx=5,ipady=5)

f_name = ttk.Label(root,text="First Name",font="Aptos 15 normal")
f_name.grid(row=1,column=0,padx=10,pady=10)

input_f_name = ttk.Entry(root,width=15,font="Aptos 15 normal")
input_f_name.grid(row=1,column=1,padx=10,pady=10)

l_name = ttk.Label(root,text="Last Name",font="Aptos 15 normal")
l_name.grid(row=1,column=2,padx=10,pady=10)

input_l_name = ttk.Entry(root,width=15,font="Aptos 15 normal")
input_l_name.grid(row=1,column=3,padx=10,pady=10)


birth_day = ttk.Label(root,text="Birth_day",font="Aptos 15 normal")
birth_day.grid(row=2,column=0,padx=10,pady=10)


input_birth_day = DateEntry(root,font="Aptos 15 normal")
input_birth_day.grid(row=2,column=1,columnspan=4,padx=10,pady=10,sticky="we")

gender = ttk.Label(root,text="Gender",font="Aptos 15 normal")
gender.grid(row=3,column=0,padx=10,pady=10)

g= StringVar()
g.set("none")
input_gender1 = ttk.Radiobutton(root,text="Male",variable=g,value="M")
input_gender1.grid(row=3,column=1,padx=10,pady=10,sticky="w")

input_gender2 = ttk.Radiobutton(root,text="Female",variable=g,value="F")
input_gender2.grid(row=3,column=2,padx=10,pady=10,sticky="w")

country = ttk.Label(root,text="Country",font="Aptos 15 normal")
country.grid(row=4,column=0,padx=10,pady=10)

input_country = ttk.Combobox(root,width=15,font="Aptos 15 normal",values=all_countries)
input_country.grid(row=4,column=1,columnspan=4,padx=10,pady=10,sticky="we")

address = ttk.Label(root,text="Address",font="Aptos 15 normal")
address.grid(row=5,column=0,padx=10,pady=10)

input_address = Text(root,width=15,font="Aptos 15 normal",height=5)
input_address.grid(row=5,column=1,columnspan=4,padx=10,pady=10,sticky="we")

save = ttk.Button(root,text="Save",command=profile)
save.grid(row=6,column=1,padx=10,pady=10,sticky="e")

clear = ttk.Button(root,text="Clear",command=clean)
clear.grid(row=6,column=2,padx=10,pady=10,sticky="w")

root.mainloop()
