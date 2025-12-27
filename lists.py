artists=[ 
    "taylor swift", 
    "harry styles", 
    "sabrina carpenter",
    "conan gray", 
    "gracie abrams", ]
print(artists[1:3]) #slicing
print(artists) #printing
print(len(artists)) #length
artists=artists[::-1] #reverse
print(artists)
artists.append("louis tomlinson") #new element
print(artists)
artists.remove("gracie abrams")
print(artists) 
print(artists.index("harry styles"))