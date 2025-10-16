import java.sql.*;
import java.util.*;

public class Patient {
    private static final String DB_URL = "jdbc:mysql://localhost:3306/medical_db";
    private static final String USER = "root";
    private static final String PASS = "12345";

    public static void main(String[] args) {
        if (args.length == 0) {
            System.out.println("Usage: java Patient <command> [args]");
            return;
        }

        String command = args[0];

        try {
            Class.forName("com.mysql.cj.jdbc.Driver");
            Connection conn = DriverManager.getConnection(DB_URL, USER, PASS);

            switch (command) {
                case "add":
                    if (args.length != 4) {
                        System.out.println("Usage: java Patient add <name> <contact> <history>");
                        return;
                    }
                    addPatient(conn, args[1], args[2], args[3]);
                    break;
                case "view":
                    viewPatients(conn);
                    break;
                case "update":
                    if (args.length != 5) {
                        System.out.println("Usage: java Patient update <id> <name> <contact> <history>");
                        return;
                    }
                    updatePatient(conn, Integer.parseInt(args[1]), args[2], args[3], args[4]);
                    break;
                case "delete":
                    if (args.length != 2) {
                        System.out.println("Usage: java Patient delete <id>");
                        return;
                    }
                    deletePatient(conn, Integer.parseInt(args[1]));
                    break;
                default:
                    System.out.println("Invalid command");
            }

            conn.close();
        } catch (Exception e) {
            System.out.println("Error: " + e.getMessage());
        }
    }

    private static void addPatient(Connection conn, String name, String contact, String history) throws SQLException {
        String sql = "INSERT INTO patients(name, contact, history) VALUES(?, ?, ?)";
        PreparedStatement pstmt = conn.prepareStatement(sql);
        pstmt.setString(1, name);
        pstmt.setString(2, contact);
        pstmt.setString(3, history);
        int rows = pstmt.executeUpdate();
        if (rows > 0) {
            System.out.println("Patient added successfully");
        } else {
            System.out.println("Failed to add patient");
        }
        pstmt.close();
    }

    private static void viewPatients(Connection conn) throws SQLException {
        String sql = "SELECT * FROM patients";
        Statement stmt = conn.createStatement();
        ResultSet rs = stmt.executeQuery(sql);

        List<String> patients = new ArrayList<>();
        while (rs.next()) {
            int id = rs.getInt("id");
            String name = rs.getString("name");
            String contact = rs.getString("contact");
            String history = rs.getString("history");
            patients.add(String.format("{\"id\":%d,\"name\":\"%s\",\"contact\":\"%s\",\"history\":\"%s\"}", id, name, contact, history));
        }

        System.out.println("[" + String.join(",", patients) + "]");

        rs.close();
        stmt.close();
    }

    private static void updatePatient(Connection conn, int id, String name, String contact, String history) throws SQLException {
        String sql = "UPDATE patients SET name=?, contact=?, history=? WHERE id=?";
        PreparedStatement pstmt = conn.prepareStatement(sql);
        pstmt.setString(1, name);
        pstmt.setString(2, contact);
        pstmt.setString(3, history);
        pstmt.setInt(4, id);
        int rows = pstmt.executeUpdate();
        if (rows > 0) {
            System.out.println("Patient updated successfully");
        } else {
            System.out.println("Failed to update patient");
        }
        pstmt.close();
    }

    private static void deletePatient(Connection conn, int id) throws SQLException {
        String sql = "DELETE FROM patients WHERE id=?";
        PreparedStatement pstmt = conn.prepareStatement(sql);
        pstmt.setInt(1, id);
        int rows = pstmt.executeUpdate();
        if (rows > 0) {
            System.out.println("Patient deleted successfully");
        } else {
            System.out.println("Failed to delete patient");
        }
        pstmt.close();
    }
}
