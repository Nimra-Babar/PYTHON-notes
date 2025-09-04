# #dictionaries are used to store keys and values

# #unorderd mutable and doesnot support duplication
# info={   
#     "key":"vALUE",
#     "key2":"value2",
#     "name":"nimra",
#     "age":20,
# #     "is_adult":True,
# #     "is_married":False,
# #     "favorite_food":["chickenBiryani","noodles","lays","chocolate","piza","cocomo","jally"],
#   "bestfrnd":{ "name":"Ume_roman","age":18,"is_married":False}, #nested dictionary
#   "frnds":("Ume_roman","Ume_roman","Ume_roman")
# }
# info["name"]="Nimra"
# print("Dictionary values:",info)
# info["teavher"]="HABIB"
# print("Dictionary values:",info)
# print("keys of dictionary:",info.keys())
# print("values of dictionary:",info.values())
# print("items of dictionary:",info.items())  #return key value pairs as a tuple
# print("length of dictionary:",len(info))
# print("type of dictionary:",type(info))
# print("name of dictionary:",info["name"])
# print()
# #accessing a dictionary
# print("value of key name:",info["name"])
# #print(info["age"]) #if key doesnot exist it will throw an error

# #accessing a dictionary with get() method
# print("value of key name:",info.get("name"))    #get method doesnot throw an error
# print("value of key age:",info.get("age","not found"))

# #upadting a dictionary
# info["name"]="Nimra"
# print("updated dictionary values:",info)

# info.update({"class":"10th","section":"A"})
# print("updated dictionary values:",info)

# #deleting a dictionary item
# del info["name"]
# print("updated dictionary values:",info)

# #looping through a dictionary
# for key in info:
#     print(key)

# for key in info.values():
#     print(key)

# for key,value in info.items():
#     print(key,value)

# #checking if key exists
# if "name" in info:
#     print("yes name exists")
# else:
#     print("no name doesnot exists")

# #copying a dictionary
# info2=info.copy()
# print("copy of dictionary",info2)

# #nested dictionary
# print("bestfrnd name:",info["bestfrnd"]["name"])

# #clearing a dictionary
# info.clear()
# print("updated dictionary values:",info)



#practise
dic={}
x=int(input("enter marks of PHY  :"))
dic.update({"PHY":x})
x=int(input("enter marks of CHEM :"))
dic.update({"CHEM":x})
x=int(input("enter marks of MATH :"))
dic.update({"MATH":x})
x=int(input("enter marks of ENG :"))
dic.update({"ENG":x})
x=int(input("enter marks of CIV :"))
dic.update({"CIV":x})
print(dic)