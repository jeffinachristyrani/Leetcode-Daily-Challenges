class Solution {
    public int minimumAverageDifference(int[] nums) {
        int n=nums.length;
        long minv=Long.MAX_VALUE;
        int mini=0;
        long totalsum=0;
        for(int i=0;i<n;i++){
            totalsum+=nums[i];
        }
        long sum=0;
        for(int i=0;i<n;i++){
            sum+=nums[i];
            long avg1=sum/(i+1);
            long avg2=0;
            if((n-i-1)>0){
                avg2=(totalsum-sum)/(n-i-1);
            }
            long val=Math.abs(avg1-avg2);
            if(val<minv){
                minv=val;
                mini=i;
            }
        }
        return mini;
    }
}
