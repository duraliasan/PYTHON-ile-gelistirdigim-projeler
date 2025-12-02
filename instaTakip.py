import json

followingdata = open("following.json").read()
newfdata = json.loads(followingdata)
followinglist = []

followersdata = open("followers.json").read()
newffdata = json.loads(followersdata)
followerslist = []

for x in range(len(newfdata["relationships_following"])):
         followinglist.append(newfdata["relationships_following"][x]["string_list_data"][0]["value"])

for y in range(len(newffdata)):
         followerslist.append(newffdata[y]["string_list_data"][0]["value"])

print("\nTakip etmeyenler\n")
for z in range(len(followinglist)):
    if followinglist[z] in followerslist:
        pass
    else:
        print(f" @{followinglist[z]} ")

print("\n\nTakip etmediklerin\n")
for z in range(len(followerslist)):
    if followerslist[z] in followinglist:
        pass
    else:
        print(f" @{followerslist[z]} ")