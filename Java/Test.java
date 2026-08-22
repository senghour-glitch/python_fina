
import java.util.Scanner;

class Students{
    private int id;
    private String name, gender;
    private double score1,score2, score3,total;
    
    public int getID(){
        return id;
    }
    
    public void Input(){
        Scanner cin=new Scanner(System.in);
        System.out.println("Enter ID:");
        id=cin.nextInt();
        System.out.println("Enter Name:");
        name=cin.next();
        System.out.println("Enter Gender:");
        gender=cin.next();
        System.out.println("Enter Score1:");
        score1=cin.nextDouble();
        System.out.println("Enter Score2:");
        score2=cin.nextDouble();
        System.out.println("Enter Score3:");
        score3=cin.nextDouble();

    }
    public double Total(){
        return (total=score1 + score2+score3);
    }
    public double Average(){
        double avg=Total()/3;
        return avg;
    }
    String Grand(){
        String grand =(Average()<=100 && Average()>90)? "A"
                :(Average()<=90 && Average()>80)?"B"
                        :(Average()<=80 && Average()>70)?"C"
                                :(Average()<=70 && Average()>60)?"D"
                                        :(Average()<=60 && Average()>50)?"E"
                                                :"F";
        return grand;
    }
    public void Output(){
        System.out.println(id+"\t"+name+"\t"+gender+"\t"+Total()+"\t"+Average()+"\t"+Grand()+"\t");
    }
}

public class Test{


    public static void main(String[] args) {
        
        Students obj[] = new Students[10];
        Scanner cin=new Scanner (System.in);
        int n;
        System.out.println("Enter Number of Students:");
        n=cin.nextInt();
        for(int i=0; i<n; i++){
            obj[i]=new Students();
            obj[i].Input();
            
        }
        System.out.println("------------------Output---------------------");
        for(int i=0; i<n; i++){
            obj[i].Output();
        }
        System.out.println("------------------Search----------------------");
        int search_id;
        boolean check = false;
        System.out.println("Enter ID to Search:");
        search_id=cin.nextInt();
        for(int i=0; i<n; i++){
            if(search_id==obj[i].getID()){
                System.out.println("Search Success!");
                check = true;
            }
        }
        if(check==false){
            System.out.println("Search not Found!!");
            
        }
        
    }

}
