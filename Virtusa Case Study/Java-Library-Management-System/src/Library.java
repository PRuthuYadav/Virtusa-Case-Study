import java.util.ArrayList;
import java.util.Scanner;

public class Library{
    ArrayList<Book> books=new ArrayList<>();
    ArrayList<User> users=new ArrayList<>();
    Scanner sc=new Scanner(System.in);

    public void addBook(){
        System.out.print("Enter book id: ");
        int id=sc.nextInt();
        sc.nextLine();
        System.out.print("Enter title: ");
        String title=sc.nextLine();
        System.out.print("Enter author: ");
        String author=sc.nextLine();
        books.add(new Book(id, title, author));
        System.out.println("Book added successfully.");
    }

    public void viewBooks(){
        for (Book b : books){
            b.displayBook();
        }
    }

    public void registerUser(){
        System.out.print("Enter user id: ");
        int id=sc.nextInt();
        sc.nextLine();
        System.out.print("Enter user name: ");
        String name = sc.nextLine();
        users.add(new User(id, name));
        System.out.println("User registered successfully.");
    }

    public void issueBook(){
        System.out.print("Enter book id to issue: ");
        int id=sc.nextInt();
        for (Book b : books) {
            if (b.bookId == id && !b.isIssued) {
                b.isIssued = true;
                System.out.println("Book issued successfully.");
                return;
            }
        }
        System.out.println("Book not available.");
    }

    public void returnBook(){
        System.out.print("Enter book id to return: ");
        int id=sc.nextInt();
        for (Book b : books){
            if (b.bookId == id && b.isIssued){
                b.isIssued = false;
                System.out.println("Book returned successfully.");
                return;
            }
        }
        System.out.println("Invalid book id or book was not issued.");
    }

    public void searchBook(){
        sc.nextLine();
        System.out.print("Enter title or author: ");
        String text=sc.nextLine().toLowerCase();
        for (Book b : books) {
            if (b.title.toLowerCase().contains(text) || b.author.toLowerCase().contains(text)) {
                b.displayBook();
            }
        }
    }
}
