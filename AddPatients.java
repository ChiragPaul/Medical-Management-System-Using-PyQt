import java.sql.*;
import java.util.*;

public class AddPatients {
public static void main(String[] args) {
	Connection con = null;
	Statement st = null;
	Scanner sc = new Scanner(System.in);

	try {
		Class.forName("com.mysql.cj.jdbc.Driver");

		con = DriverManager.getConnection("jdbc:mysql://localhost:3306/healthcare_db", "root", "root123");

		st = con.createStatement();

		System.out.print("Enter Patient Name: ");
		String name = sc.nextLine();
		System.out.print("Enter Patient Age: ");
		int age = sc.nextInt();
		sc.nextLine(); // consume leftover newline
		System.out.print("Enter Contact Number: ");
		String contact = sc.nextLine();

		String query = "INSERT INTO patients(name, age, contact) VALUES('" + name + "', " + age + ", '" + contact + "')";
		int rows = st.executeUpdate(query);

		if (rows > 0)
			System.out.println(" Patient added successfully!");
		else
			System.out.println(" Failed to add patient!");

		st.close();
		con.close();
	} catch (Exception e) {
		System.out.println(" Error: " + e.getMessage());
	}
}
}
