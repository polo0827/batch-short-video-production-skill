# Privacy Notes

This repository is designed to be published without private client footage or creator identity data.

## Do Not Publish

Do not commit:

- raw videos from clients, students, children, customers, staff, or private events;
- local absolute paths that reveal a computer username or company folder;
- phone numbers, addresses, emails, WeChat IDs, license plates, documents, invoices, or student lists;
- paid fonts, paid stock assets, music, sound effects, or downloaded commercial media;
- final client exports unless publication permission is confirmed.

## Before Uploading

Run a text search for:

```text
C:\Users
BaiduNetdisk
WeChat
phone
email
address
client names
real brand names
```

Then check the Git commit author:

```text
git log --format="%h %an <%ae> %s"
```

Use a neutral author or your GitHub no-reply email if the repository will be public.
