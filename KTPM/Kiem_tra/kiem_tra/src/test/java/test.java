import org.junit.jupiter.api.Test;

import static org.junit.jupiter.api.Assertions.assertEquals;

import static com.ktpm.Main.gcd;

public class test {
    @Test
    void TC1() {
        assertEquals(1, gcd(0, 1));
    }
    @Test
    void TC2() {
        assertEquals(1, gcd(1, 0));
    }
    @Test
    void TC3() {
        assertEquals(2, gcd(2, 2));
    }
    @Test
    void TC4() {
        assertEquals(2, gcd(4, 2));
    }
    @Test
    void TC5() {
        assertEquals(2, gcd(2, 6));
    }
    @Test
    void TC6() {
        assertEquals(3, gcd(3, 12));
    }
}
