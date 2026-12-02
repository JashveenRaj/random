package Linear_Search;

import java.util.Scanner;

public class FindingeElementInRange {
    public static void main(String[] args) {
        Scanner sc = new Scanner(System.in);
        int[] arr = {1,2,6,3,4,9,7,5,8};
        int start = sc.nextInt();
        int end = sc.nextInt();
        int target = sc.nextInt();
        boolean output = ExistInRange(arr,start,end,target);
        System.out.println(output);
        sc.close();
    }

    static boolean ExistInRange(int[] arr, int start, int end, int target){
        for(int i=start; i<=end ; i++){
            if (arr[i] == target){
                return true;
            }
        }
        return false;
    }
}
