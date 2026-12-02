def longest_incresing_subsequence(l=[]):
    dp =[1]*len(l)
    for i in range(len(l)):
        for j in range(i):
            if l[j]<l[i]:
                dp[i]= max(dp[i], dp[j]+1)
    
    return max(dp)
print(longest_incresing_subsequence([100,90,1,2,3]))





def lds(arr):
    dp = [1] * len(arr)

    for i in range(len(arr)):
        for j in range(i):
            if arr[j] > arr[i]:   # only change from LIS
                dp[i] = max(dp[i], dp[j] + 1)

    return max(dp)

print(lds([5, 4, 3, 8]))  # 3)




def twod_dp_lis(arr):
    arr.sort()
    n= len(arr)
    dp=[1]*len(arr)
    for i in range(len(arr)):
       for j in range(i):
           if arr[j][0]< arr[i][0] and arr[j][1]< arr[i][1]:
               dp[i]= max(dp[i], dp[j]+1)
    
    return max(dp)


print(twod_dp_lis([[5,4],[6,4],[6,7],[2,3]]))