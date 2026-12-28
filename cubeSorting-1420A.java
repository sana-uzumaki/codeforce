import java.util.*;

public class Main {
    public static void main(String... sana) {
        Scanner sc = new Scanner(System.in);

        int t = sc.nextInt();

        while (t > 0) {
            t--;

            int n = sc.nextInt();
            long prev = sc.nextLong();
            boolean flag = true;

            for (int j = 1; j < n; j++) {
                long next = sc.nextLong();

                if (next >= prev) {
                    flag = false;

                    for (int k = j + 1; k < n; k++) {
                        sc.nextLong();
                    }

                    break;
                }

                prev = next;
            }

            System.out.println(flag ? "No" : "Yes");
        }
    }
}
