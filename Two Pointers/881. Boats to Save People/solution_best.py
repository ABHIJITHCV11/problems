class Solution:
    def numRescueBoats(self, people: list[int], limit: int) -> int:
        
        # [3,5,3,4]

  
        
        people.sort()
        l, r = 0, len(people)-1
        boats = 0

        while l <= r: # check the equal
            weight = people[l] + people[r]

            if weight <= limit:
                boats +=1
                l+=1
                r-=1

            elif weight > limit:
                boats +=1
                r-=1
        

        return boats