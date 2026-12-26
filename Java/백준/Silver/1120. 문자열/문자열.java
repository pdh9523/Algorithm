import java.io.BufferedReader;
import java.io.InputStreamReader;
import java.util.StringTokenizer;

class Main {
	public static void main(String[] args) throws Exception {
		BufferedReader br = new BufferedReader(new InputStreamReader(System.in));
		StringTokenizer st = new StringTokenizer(br.readLine());

		String a = st.nextToken();
		String b = st.nextToken();

		int ans = b.length();

		for (int i=0; i<b.length() - a.length() + 1; i++) {
			int now = 0;
			for (int j=0; j<a.length(); j++) {
				now += (a.charAt(j) != b.charAt(i+j)) ? 1 : 0;
			}
			ans = Math.min(ans, now);
		}
		System.out.println(ans);
	}
}