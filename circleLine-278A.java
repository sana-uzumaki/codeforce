import java.util.*;

public class Main {
    public static void main(String... sana) {
        Scanner sc = new Scanner(System.in);
        long n = sc.nextLong();
        long m = sc.nextLong();
        long prev = 1;
        long res = 0;
        while (m > 0) {
            m -= 1;
            long cur = sc.nextLong();
            if (prev > cur) {
                res += n - prev + cur;
            } else {
                res += cur - prev;
            }
            prev = cur;
        }
        System.out.println(res);
    }
}
