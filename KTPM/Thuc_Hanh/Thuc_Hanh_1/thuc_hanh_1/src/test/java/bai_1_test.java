import org.junit.jupiter.api.Test;

import com.cai_dat.Main;

import static org.junit.jupiter.api.Assertions.assertAll;
import static org.junit.jupiter.api.Assertions.assertEquals;

public class bai_1_test {
    @Test void b1_TC1()          
        { assertEquals(-1, Main.findFirstDivisibleBy5(null)); }
    @Test void b1_TC2()         
        { assertEquals(-1, Main.findFirstDivisibleBy5(new int[]{})); }
    @Test void b1_TC3()       
        { assertEquals(10, Main.findFirstDivisibleBy5(new int[]{10, 3, 7})); }
    @Test void b1_TC4()   
        { assertEquals(-1, Main.findFirstDivisibleBy5(new int[]{-5})); }
    @Test void b1_TC5()
        { assertEquals(-1, Main.findFirstDivisibleBy5(new int[]{3})); }
    @Test void b1_TC6()      
        { assertEquals(10, Main.findFirstDivisibleBy5(new int[]{-5, 10})); }
    @Test void b1_TC7()    
        { assertEquals(5, Main.findFirstDivisibleBy5(new int[]{0, 5})); }
    @Test void b1_L1()               
        { assertEquals(10, Main.findFirstDivisibleBy5(new int[]{10, 1, 2, 3, 4})); }
    @Test void b1_L2()               
        { assertEquals(10, Main.findFirstDivisibleBy5(new int[]{3, 10, 2, 1, 4})); }
    @Test void b1_L3()              
        { assertEquals(10, Main.findFirstDivisibleBy5(new int[]{3, -5, 10, 1, 2})); }
    @Test void b1_L4()         
        { assertEquals(10, Main.findFirstDivisibleBy5(new int[]{1, 2, 3, 10, 7})); }
    @Test void b1_L5()               
        { assertEquals(10, Main.findFirstDivisibleBy5(new int[]{1, 2, 3, 4, 10})); }
    @Test void b1_L6()          
        { assertEquals(-1, Main.findFirstDivisibleBy5(new int[]{1, 2, 3, 4, 6})); }
}
