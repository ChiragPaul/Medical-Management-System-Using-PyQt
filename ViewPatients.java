import java.sql.*;

public class ViewPatients {
public static void main(String[] args) {
	Connection con = null;
	Statement st = null;
	ResultSet rs = null;

	try {
		Class.forName("com.mysql.cj.jdbc.Driver");

		con = DriverManager.getConnection("jdbc:mysql://localhost:3306/healthcare_db", "root", "root123");

		st = con.createStatement();

		String query = "SELECT * FROM patients";

		rs = st.executeQuery(query);

		System.out.println("\n===== Patient Records =====");
		System.out.printf("%-5s %-20s %-5s %-15s\n", "ID", "Name", "Age", "Contact");
		System.out.println("-----------------------------------------------");

		while (rs.next()) {
			int id = rs.getInt("id");
			String name = rs.getString("name");
			int age = rs.getInt("age");
			String contact = rs.getString("contact");

			System.out.printf("%-5d %-20s %-5d %-15s\n", id, name, age, contact);
		}

		rs.close();
		st.close();
		con.close();
	} catch (Exception e) {
		System.out.println("❌ Error: " + e.getMessage());
	}
}
}
