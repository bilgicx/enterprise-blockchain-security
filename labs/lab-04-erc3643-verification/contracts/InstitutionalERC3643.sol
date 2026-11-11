// SPDX-License-Identifier: MIT
pragma solidity ^0.8.24;

import "./interfaces/IERC3643.sol";
import "./interfaces/IIdentityRegistry.sol";
import "./interfaces/IModularCompliance.sol";
import "./EIP1153TransientMutex.sol";

/**
 * @title InstitutionalERC3643
 * @notice Production-grade permissioned security token implementing the ERC-3643 (T-REX) standard
 * with decoupled ONCHAINID identity registry verification, modular compliance checks,
 * judicial forcedTransfer asset recovery, and EIP-1153 transient mutex protection.
 */
contract InstitutionalERC3643 is IERC3643, EIP1153TransientMutex {
    string private _name;
    string private _symbol;
    uint8 private constant _decimals = 18;
    uint256 private _totalSupply;

    address public owner;
    address public agent;
    bool private _paused;

    IIdentityRegistry public identityRegistry;
    IModularCompliance public compliance;

    mapping(address => uint256) private _balances;
    mapping(address => mapping(address => uint256)) private _allowances;
    mapping(address => bool) private _frozen;

    // --- Custom Errors ---
    error UnauthorizedCaller();
    error TokenIsPaused();
    error WalletIsFrozen(address wallet);
    error IdentityNotVerified(address wallet);
    error ComplianceRuleRejected(address from, address to, uint256 amount);
    error InsufficientBalance(address from, uint256 available, uint256 required);
    error InsufficientAllowance(address spender, uint256 current, uint256 required);
    error ZeroAddressNotAllowed();

    modifier onlyOwner() {
        if (msg.sender != owner) revert UnauthorizedCaller();
        _;
    }

    modifier onlyAgent() {
        if (msg.sender != agent && msg.sender != owner) revert UnauthorizedCaller();
        _;
    }

    modifier whenNotPaused() {
        if (_paused) revert TokenIsPaused();
        _;
    }

    constructor(
        string memory tokenName,
        string memory tokenSymbol,
        address identityRegistryAddress,
        address complianceAddress,
        address complianceAgent
    ) {
        if (identityRegistryAddress == address(0) || complianceAddress == address(0)) {
            revert ZeroAddressNotAllowed();
        }
        _name = tokenName;
        _symbol = tokenSymbol;
        owner = msg.sender;
        agent = complianceAgent == address(0) ? msg.sender : complianceAgent;
        identityRegistry = IIdentityRegistry(identityRegistryAddress);
        compliance = IModularCompliance(complianceAddress);
        _paused = false;
    }

    // --- Metadata & View Functions ---
    function name() external view override returns (string memory) { return _name; }
    function symbol() external view override returns (string memory) { return _symbol; }
    function decimals() external pure override returns (uint8) { return _decimals; }
    function totalSupply() external view override returns (uint256) { return _totalSupply; }
    function balanceOf(address account) external view override returns (uint256) { return _balances[account]; }
    function isFrozen(address account) external view override returns (bool) { return _frozen[account]; }
    function isPaused() external view override returns (bool) { return _paused; }
    function allowance(address tokenOwner, address spender) external view override returns (uint256) {
        return _allowances[tokenOwner][spender];
    }

    // --- Regulatory Pre-Check ---
    function canTransfer(address from, address to, uint256 amount) public view override returns (bool) {
        if (_paused) return false;
        if (_frozen[from] || _frozen[to]) return false;
        if (from == address(0) || to == address(0)) return false;
        if (_balances[from] < amount) return false;
        if (!identityRegistry.isVerified(from) || !identityRegistry.isVerified(to)) return false;
        if (!compliance.canTransfer(from, to, amount)) return false;
        return true;
    }

    // --- Transfer Functions ---
    function transfer(address to, uint256 amount) external override whenNotPaused nonReentrant returns (bool) {
        _executeTransfer(msg.sender, to, amount);
        return true;
    }

    function approve(address spender, uint256 amount) external override whenNotPaused returns (bool) {
        if (spender == address(0)) revert ZeroAddressNotAllowed();
        _allowances[msg.sender][spender] = amount;
        emit Approval(msg.sender, spender, amount);
        return true;
    }

    function transferFrom(address from, address to, uint256 amount) external override whenNotPaused nonReentrant returns (bool) {
        uint256 currentAllowance = _allowances[from][msg.sender];
        if (currentAllowance < amount) revert InsufficientAllowance(msg.sender, currentAllowance, amount);
        _allowances[from][msg.sender] = currentAllowance - amount;
        _executeTransfer(from, to, amount);
        return true;
    }

    function _executeTransfer(address from, address to, uint256 amount) internal {
        if (_frozen[from]) revert WalletIsFrozen(from);
        if (_frozen[to]) revert WalletIsFrozen(to);
        if (_balances[from] < amount) revert InsufficientBalance(from, _balances[from], amount);

        // Identity verification gate
        if (!identityRegistry.isVerified(from)) revert IdentityNotVerified(from);
        if (!identityRegistry.isVerified(to)) revert IdentityNotVerified(to);

        // Dynamic compliance verification gate
        if (!compliance.canTransfer(from, to, amount)) revert ComplianceRuleRejected(from, to, amount);

        // Solvency-conserving state execution
        _balances[from] -= amount;
        _balances[to] += amount;

        // Post-transfer compliance notification
        compliance.transferred(from, to, amount);

        emit Transfer(from, to, amount);
    }

    // --- Institutional Mint & Burn ---
    function mint(address to, uint256 amount) external onlyAgent nonReentrant returns (bool) {
        if (to == address(0)) revert ZeroAddressNotAllowed();
        if (!identityRegistry.isVerified(to)) revert IdentityNotVerified(to);

        _totalSupply += amount;
        _balances[to] += amount;
        compliance.created(to, amount);

        emit Transfer(address(0), to, amount);
        return true;
    }

    function burn(address from, uint256 amount) external onlyAgent nonReentrant returns (bool) {
        if (_balances[from] < amount) revert InsufficientBalance(from, _balances[from], amount);

        _balances[from] -= amount;
        _totalSupply -= amount;
        compliance.destroyed(from, amount);

        emit Transfer(from, address(0), amount);
        return true;
    }

    // --- Judicial Recovery Protocols ---
    function forcedTransfer(address from, address to, uint256 amount) external override onlyAgent nonReentrant returns (bool) {
        if (to == address(0)) revert ZeroAddressNotAllowed();
        if (_balances[from] < amount) revert InsufficientBalance(from, _balances[from], amount);
        if (!identityRegistry.isVerified(to)) revert IdentityNotVerified(to);

        _balances[from] -= amount;
        _balances[to] += amount;
        compliance.transferred(from, to, amount);

        emit ForcedTransfer(from, to, amount, msg.sender);
        emit Transfer(from, to, amount);
        return true;
    }

    function recoveryAddress(address lostWallet, address newWallet) external override onlyAgent nonReentrant returns (bool) {
        if (newWallet == address(0)) revert ZeroAddressNotAllowed();
        uint256 balance = _balances[lostWallet];
        
        // Transfer all balances to new verified wallet
        _balances[lostWallet] = 0;
        _balances[newWallet] += balance;

        emit AddressRecovered(lostWallet, newWallet, msg.sender);
        emit Transfer(lostWallet, newWallet, balance);
        return true;
    }

    function freezeAddress(address target) external override onlyAgent returns (bool) {
        _frozen[target] = true;
        emit AddressFrozen(target, true, msg.sender);
        return true;
    }

    function unfreezeAddress(address target) external override onlyAgent returns (bool) {
        _frozen[target] = false;
        emit AddressFrozen(target, false, msg.sender);
        return true;
    }

    function pause() external override onlyAgent {
        _paused = true;
        emit Paused(msg.sender);
    }

    function unpause() external override onlyAgent {
        _paused = false;
        emit Unpaused(msg.sender);
    }
}
