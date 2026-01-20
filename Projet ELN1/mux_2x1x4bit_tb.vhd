--------------------------------------------------------------------------------
-- Company: 
-- Engineer: HERY / VALLADON - B217 - POSTE 11
--
-- Create Date:   
-- Design Name:   
-- Module Name:   
-- Project Name:  wheather_system
-- Target Device:  
-- Tool versions:  
-- Description:   
-- 
-- VHDL Test Bench Created by ISE for module: mux_2x1x4bit
-- 
-- Dependencies:
-- 
-- Revision:
-- Revision 0.01 - File Created
-- Additional Comments:
--
-- Notes: 
-- This testbench has been automatically generated using types std_logic and
-- std_logic_vector for the ports of the unit under test.  Xilinx recommends
-- that these types always be used for the top-level I/O of a design in order
-- to guarantee that the testbench will bind correctly to the post-implementation 
-- simulation model.
--------------------------------------------------------------------------------
LIBRARY ieee;
USE ieee.std_logic_1164.ALL;
 
-- Uncomment the following library declaration if using
-- arithmetic functions with Signed or Unsigned values
USE ieee.numeric_std.ALL;
 
ENTITY mux_2x1x4bit_tb IS
END mux_2x1x4bit_tb;
 
ARCHITECTURE behavior OF mux_2x1x4bit_tb IS 
 
    -- Component Declaration for the Unit Under Test (UUT)
 
    COMPONENT mux_2x1x4bit
    PORT(
         binary_code : IN  std_logic_vector(3 downto 0);
         wheathercock : IN  std_logic_vector(3 downto 0);
         code_select : IN  std_logic;
         not_code_display : OUT  std_logic_vector(3 downto 0)
        );
    END COMPONENT;
    

   --Inputs
   signal binary_code : std_logic_vector(3 downto 0) := (others => '0');
   signal wheathercock : std_logic_vector(3 downto 0) := (others => '0');
   signal code_select : std_logic := '0';

 	--Outputs
   signal not_code_display : std_logic_vector(3 downto 0);
   -- No clocks detected in port list. Replace <clock> below with 
   -- appropriate port name 
 
--   constant <clock>_period : time := 10 ns;
 
BEGIN
 
	-- Instantiate the Unit Under Test (UUT)
   uut: mux_2x1x4bit PORT MAP (
          binary_code => binary_code,
          wheathercock => wheathercock,
          code_select => code_select,
          not_code_display => not_code_display
        );

   -- Clock process definitions
--   <clock>_process :process
--   begin
--		<clock> <= '0';
--		wait for <clock>_period/2;
--		<clock> <= '1';
--		wait for <clock>_period/2;
--   end process;
 

   -- Stimulus process
--   stim_proc: process
--   begin		
      -- hold reset state for 100 ns.
--      wait for 100 ns;	

--      wait for <clock>_period*10;

      -- insert stimulus here 

--      wait;
--   end process;

code_select <= '0', '1' after 320 ns;
wheathercock <= "0000", "0001" after 20 ns, "0011" after 40 ns, "0010" after 60 ns, "0110" after 80 ns, "0111" after 100 ns, "0101" after 120 ns, "0100" after 140 ns, "1100" after 160 ns, "1101" after 180 ns, "1111" after 200 ns, "1110" after 220 ns, "1010" after 240 ns, "1011" after 260 ns, "1001" after 280 ns, "1000" after 300 ns, "0000" after 320 ns,
 "0001" after 340 ns, "0011" after 360 ns, "0010" after 380 ns, "0110" after 400 ns, "0111" after 420 ns, "0101" after 440 ns, "0100" after 460 ns, "1100" after 480 ns, "1101" after 500 ns, "1111" after 520 ns, "1110" after 540 ns, "1010" after 560 ns, "1011" after 580 ns, "1001" after 600 ns, "1000" after 620 ns;
binary_code <= "0000", "0001" after 20 ns, "0010" after 40 ns, "0011" after 60 ns, "0100" after 80 ns, "0101" after 100 ns, "0110" after 120 ns, "0111" after 140 ns, "1000" after 160 ns, "1001" after 180 ns, "1010" after 200 ns, "1011" after 220 ns, "1100" after 240 ns, "1101" after 260 ns, "1110" after 280 ns, "1111" after 300 ns, "0000" after 320 ns,
 "0001" after 340 ns, "0010" after 360 ns, "0011" after 380 ns, "0100" after 400 ns, "0101" after 420 ns, "0110" after 440 ns, "0111" after 460 ns, "1000" after 480 ns, "1001" after 500 ns, "1010" after 520 ns, "1011" after 540 ns, "1100" after 560 ns, "1101" after 580 ns, "1110" after 600 ns, "1111" after 620 ns;

END;