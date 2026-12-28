#multiples.py

#If we list all the natural numbers below 10 that are multiples of 3 or 5, we get 3, 5, 6 and 9. The sum of these multiples is 23.
#Find the sum of all the multiples of 3 or 5 below 1000.
multiples = [3,5,6,9]
sumsPer10s =[23]
differences = [0]
sum=23

for i in range(10,1000):
    if i%3==0 or i%5==0:
        sum+=i
        multiples.append(i)
    if i%10==0:
        differences.append(sum - sumsPer10s[-1])
        sumsPer10s.append(sum)

print("sumsPer10s: ", sumsPer10s, "\n")
print("differences Per 10s: ", differences, "\n")

print("multiples: ", multiples)

answer=sumsPer10s[-1]
print("answer: ", answer)
#
#for i in range(10, 1000):
   # if i%3==0 or i%5==0:
   #     sum+=i
#print(sum)
