bug = {
  "bug_id" : 101,
  "summary": "Login failed",
  "status" : "FAIL"
}

print(bug["status"])

# add new key value pair
bug["severity"] = "High"
print(bug)

# update value
bug["status"] = "Closed"
print(bug)

# print all keys
print(bug.keys())

# print all values as list
print(bug.values())