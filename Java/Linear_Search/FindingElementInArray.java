package Linear_Search;

public class FindingElementInArray {
    public static void main(String[] args){
        int[] arr = {1,2,3,4};
        int target = 3;
        int output = findingElement(arr,target);
        System.out.println(output);
    }

    static int findingElement(int[] arr, int target){
        for(int i=0; i<arr.length ; i++){
            if(arr[i]==target){
                return i;
            }
        }
        return -1;
    }
}
