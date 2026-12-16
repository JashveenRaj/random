// Works for Both Ascending and Descending Sorted Arrays
public class OrderAgnosticBinarySearch{ 
    public static void main(String[] args){
        // int arr[] = {-6,-2,-1,0,4,7,8};
        int arr[] = {8,7,4,0,-1,-2,-6};
        int target = -1;
        int out = FindSoln(arr,target);
        System.out.println(out);
    }

    static int FindSoln(int[] arr, int target){
        int start = 0;
        int end = arr.length-1;
        boolean IsAsc = arr[start]<arr[end]; //Start element and end element comparison is used because next to next elements maybe repeated ones
        
        while(start<=end){
            int mid = (start+end)/2; //start+(end-start)/2 is safer

            if(arr[mid] == target){
                return mid;
            }

            if(IsAsc){
                if(target<arr[mid]){
                    end = mid-1;
                }else{
                    start = mid+1;
                }
            }else{
                if(target>arr[mid]){
                    end = mid-1;
                }else{
                    start = mid+1;
                }
            }
        }
        return -1;
    }
}
