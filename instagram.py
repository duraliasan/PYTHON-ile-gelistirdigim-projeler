import json

followingdata = open("instagram/following.json").read()
newfdata = json.loads(followingdata)
followinglist = []

for x in range(len(newfdata["relationships_following"])):
         followinglist.append(newfdata["relationships_following"][x]["string_list_data"][0]["value"])


followersdata = open("instagram/followers_1.json").read()
newffdata = json.loads(followersdata)
followerslist = []

for x in range(len(newffdata)):
         followerslist.append(newffdata[x]["string_list_data"][0]["value"])


for x in range(len(followinglist)):
    if followinglist[x] in followerslist:
        pass
    else:
        print(f" @{followinglist[x]} ")


print("\n\n")


for x in range(len(followerslist)):
    if followerslist[x] in followinglist:
        pass
    else:
        print(f" @{followerslist[x]} ")