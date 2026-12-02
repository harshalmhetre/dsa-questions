class Solution:
    def help(self , piles , s ): # TO calculate how many hours are required to eat the banana 
        res = 0 
        for num in piles :
            res += num // s 
            if num % s  :
                res +=1 
        return res

    def minEatingSpeed(self, piles: list[int], h: int) -> int:
        if len(piles) > h :
            return 
        l = 1 # minimum no. of bananas can be eaten from the piles 
        r = max(piles) # maximum no. of bananas can be eaten from the piles 
        ans = r 
        while l <= r :
            mid = (l + r ) // 2 
            if h >= self.help(piles , mid): # check whether the all banans can be eaten with that speed or not
                ans = mid  # If possible to eat the then append that value to the ans and get the minimum speed at which we can eat all banans
                r = mid - 1
            else :
                l = mid + 1
        return ans 
