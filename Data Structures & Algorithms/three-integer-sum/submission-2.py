class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums=sorted(nums)
        total_len=len(nums)
        output_list=[]
        for i in range(len(nums)):
            first_val=nums[i]
            left=i+1
            right=total_len-1
            target=0-first_val
            while left<right:
                current_sum= nums[left]+nums[right]
                if current_sum==target:
                    triple= [first_val,nums[left],nums[right]]
                    if triple not in output_list:
                        output_list.append(triple)

                if current_sum < target:
                    left+=1
                else:
                    right-=1
        return output_list

                    
