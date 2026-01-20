----------------------------------------------------------------------------------
-- Company: 
-- Engineer: HERY / VALLADON - B217 - POSTE 11
-- 
-- Create Date:    10:32:26 12/09/2021 
-- Design Name: 
-- Module Name:    gray_decoder_4bit - Behavioral 
-- Project Name: 
-- Target Devices: 
-- Tool versions: 
-- Description: 
--
-- Dependencies: 
--
-- Revision: 
-- Revision 0.01 - File Created
-- Additional Comments: 
--
----------------------------------------------------------------------------------
library IEEE;
use IEEE.STD_LOGIC_1164.ALL;

-- Uncomment the following library declaration if using
-- arithmetic functions with Signed or Unsigned values
--use IEEE.NUMERIC_STD.ALL;

-- Uncomment the following library declaration if instantiating
-- any Xilinx primitives in this code.
--library UNISIM;
--use UNISIM.VComponents.all;

entity gray_decoder_4bit is
    Port ( weathercock : in  STD_LOGIC_VECTOR (3 downto 0);
           wind_dir : out  STD_LOGIC_VECTOR (15 downto 0));
end gray_decoder_4bit;

architecture Behavioral of gray_decoder_4bit is

begin

wind_dir <= "1111111111111110" when weathercock="0000" else
				"1111111111111101" when weathercock="0001" else
				"1111111111111011" when weathercock="0011" else
				"1111111111110111" when weathercock="0010" else
				"1111111111101111" when weathercock="0110" else
				"1111111111011111" when weathercock="0111" else
				"1111111110111111" when weathercock="0101" else
				"1111111101111111" when weathercock="0100" else
				"1111111011111111" when weathercock="1100" else
				"1111110111111111" when weathercock="1101" else
				"1111101111111111" when weathercock="1111" else
				"1111011111111111" when weathercock="1110" else
				"1110111111111111" when weathercock="1010" else
				"1101111111111111" when weathercock="1011" else
				"1011111111111111" when weathercock="1001" else
				"0111111111111111" when weathercock="1000";
				
				
end Behavioral;

