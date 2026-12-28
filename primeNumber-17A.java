import java.util.*;

public class Main {
    public static void main(String... main) {
        Scanner sc = new Scanner(System.in);
        int n = sc.nextInt();
        int prime[] = new int[n+1];
        for (int i = 2; i <= n; i++) {
            int j = i * 2;
            while (j <= n) {
                prime[j] = 1;
                j += i;
            }
        }
        int res = 0;
        for (int i = 2; i <= n; i++) {
            int p = 0;
            for (int j = 2; j <= (i / 2); j++) {
                if (i % j == 0 && prime[j] == 0) {
                    p++;
                    if (p > 2) {
                        break;
                    }
                }
            }
            if (p == 2) {
                res++;
            }
        }
        System.out.println(res);
    }
}
