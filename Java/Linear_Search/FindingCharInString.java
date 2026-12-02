package Linear_Search;

public class FindingCharInString {
    public static void main(String[] args) {
        String s = "Oombu";
        char c = 'm';
        int out = FindChar(s,c);
        System.out.println(out);
    }

    static int FindChar(String s, char c){
        char[] temp = s.toCharArray();
        for(int i=0 ; i<temp.length; i++){
            if(temp[i]==c){
                return i;
            }
        }
        return -1;
    }
}
