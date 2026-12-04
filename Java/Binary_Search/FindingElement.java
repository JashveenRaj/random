import java.util.Scanner;

public class FindingElement{
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int[] arr = {4,5,6,7,8,9,11,12};
        int target = sc.nextInt();
        int output = FoundIndex(arr,target);
        System.out.println(output);
        sc.close();
    }

    static int FoundIndex(int[] arr, int target){
        int start = 0;
        int end = arr.length-1;

        while(start<=end){
            int mid = (start+end)/2;
            if(arr[mid]==target){
                return mid;
            }else if(target>arr[mid]){
                start = mid;
            }else if (target<arr[mid]){
                end = mid;
            }
        }
        return -1;
    }
}