import org.junit.jupiter.api.Test;

import com.cai_dat.Main;

import static org.junit.jupiter.api.Assertions.assertEquals;

public class bai_2_test {

    @Test void b2_TC1()          
        { assertEquals(Integer.MIN_VALUE, Main.findSecondLargest(null)); }
    @Test void b2_TC2()         
        { assertEquals(Integer.MIN_VALUE, Main.findSecondLargest(new int[]{7})); }
    @Test void b2_TC3()       
        { assertEquals(1, Main.findSecondLargest(new int[]{1, 2})); }
    @Test void b2_TC4()      
        { assertEquals(3, Main.findSecondLargest(new int[]{5, 3})); }
    @Test void b2_TC5()        
        { assertEquals(Integer.MIN_VALUE, Main.findSecondLargest(new int[]{5, 5})); }
    @Test void b2_TC6()     
        { assertEquals(3, Main.findSecondLargest(new int[]{5, 3, 2})); }
    @Test void b2_TC7()  
        { assertEquals(4, Main.findSecondLargest(new int[]{1, 5, 2, 4, 3})); }
    @Test void b2_L1()              
        { assertEquals(Integer.MIN_VALUE, Main.findSecondLargest(new int[]{7})); }
    @Test void b2_L2()         
        { assertEquals(1, Main.findSecondLargest(new int[]{1, 2})); }
    @Test void b2_L3()         
        { assertEquals(2, Main.findSecondLargest(new int[]{1, 2, 3})); }
    @Test void b2_L4()         
        { assertEquals(2, Main.findSecondLargest(new int[]{3, 2, 1})); }
}

