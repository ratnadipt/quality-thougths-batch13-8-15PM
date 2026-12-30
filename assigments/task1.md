# Python Practice: 10 Challenges on Lists and Dictionaries

**Challenge 1: Test Case Repository**
Scenario: You are maintaining a repository of test case IDs.

Create a list containing:

- TC001
- TC002
- TC003
- TC004
- TC005
  Tasks:

1. Print the complete list.
2. Print the first test case.
3. Print the third test case.
4. Add TC006 to the list.
5. Remove TC002 from the list.
6. Print the total number of test cases.
7. Print the last test case using negative indexing.

```
Concept
 List creation, indexing, append(), remove(), len().
```

---

**Challenge 2: Bug Management System**
Scenario: You received a new bug from the testing team.

Create a dictionary with the following details:
|Key | Value|
|---|---|
bug_id| 101
title| Login button not working
severity| High
status |Open
assigned_to| Rahul

Tasks:

1. Print the complete bug details.
2. Print the bug ID.
3. Print the bug severity.
4. Update status from Open to In Progress.
5. Add a new key environment with value QA.
6. Print all dictionary keys.
7. Print all dictionary values.

```
Concepts
 Dictionary creation, accessing, updating, adding, keys(), values().
```

---

**Challenge 3: Test Execution Results**
Scenario: You have executed multiple test cases.

Create a list:

```
test_results = [
"PASS",
"FAIL",
"PASS",
"PASS",
"FAIL",
"SKIPPED"
]
```

Tasks:

1. Print the complete execution results.
2. Print the first result.
3. Replace the second result with PASS.
4. Replace the last result with FAIL.
5. Add another result PASS.
6. Remove SKIPPED if it is still present.
7. Print the total number of results.

```
Concepts
 List indexing, updating elements, append(), remove(), len().
```

---

**Challenge 4: API Test Request Payload**
Scenario: You are testing a login API and need to prepare a request payload.

Create a dictionary:

```
login_payload = {
"username": "tester01",
"password": "Test@123",
"role": "QA",
"browser": "Chrome"
}
```

Tasks:

1. Print the username.
2. Print the browser.
3. Change the browser to Firefox.
4. Change the role to Automation Tester.
5. Add a new key environment with value Staging.
6. Remove the password from the dictionary.
7. Print the updated payload.

```
Concepts
 Dictionary access, update, adding, pop().
```

---

**Challenge 5: Defect Tracking System**
Scenario: You are maintaining bug records for an application.

Create the following dictionary:

```
bug = {
"bug_id": 501,
"title": "Chatbot response is incorrect",
"severity": "Critical",
"status": "Open",
"module": "Chatbot"
}
```

Tasks:

1. Print the bug title.
2. Print the severity.
3. Update severity to High.
4. Update status to Under Investigation.
5. Add a new key reported_by with value Senior QA.
6. Add a new key priority with value P1.
7. Remove the module key.
8. Print the final dictionary.

```
Concepts
 Dictionary operations and update().
```
