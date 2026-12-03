n=int(input())
s=input()
st=""
for i in range(n):
    if s[i]=='A':
        st+=" Alpha"
    if s[i]=='B':
        st+=" Bravo"
    if s[i]=='C':
        st+=" Charlie"
print(st.strip())